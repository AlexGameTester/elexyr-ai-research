"""Reproduce the supplemental figures for “Точка покоя и обмен без ZZ”.

From the asset directory:
uv run --no-project --with numpy==2.4.6 --with matplotlib==3.11.2 python plot_xy_zz.py
Pass an output directory as the first argument to render elsewhere.
All internal frequencies, including coupling energies, are in GHz.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from numpy.linalg import eigh

OMEGA_Q = 5.0
NU_0 = 5.8
U = 0.1
MODULATION = 0.5
G_0 = 0.008
WORK_OFFSET = 0.3


def mediated_xy_zz(x, p, d, alpha_q, alpha_c, ratio):
    delta = -x
    c = 2 * delta - alpha_c
    j = d + p / delta
    k = alpha_c + 2 * delta * (ratio - 1)
    b = 4 * p * j / delta**2 + 4 * p**2 * k / (delta**3 * c)
    return j, -4 * j**2 / alpha_q + b, b


def coupler_spectrum(size, kinetic):
    indices = np.arange(1, size)
    lowering = np.diag(np.sqrt(indices), 1)
    position = np.sqrt(U) * (lowering + lowering.T)
    charge = 1j * (lowering.T - lowering) / (2 * np.sqrt(U))
    phi_levels, phi_basis = eigh(position)
    cosine = (phi_basis * np.cos(phi_levels)) @ phi_basis.T
    sine = (phi_basis * np.sin(phi_levels)) @ phi_basis.T
    harmonic = np.diag(NU_0 * np.arange(size))

    def levels(flux):
        phase = np.pi * flux if kinetic else 2 * np.pi * flux
        hamiltonian = harmonic - MODULATION * np.cos(phase) * cosine
        if not kinetic:
            hamiltonian += MODULATION * np.sin(phase) * sine
        energy, basis = eigh(hamiltonian)
        energy, basis = energy[:3], basis[:, :3]
        transitions = basis.T @ charge @ basis
        p = G_0**2 * (2 * np.sqrt(U) * abs(transitions[0, 1]))**2
        ratio = abs(transitions[1, 2] / transitions[0, 1])**2 / 2
        x = energy[1] - energy[0] - OMEGA_Q
        alpha_c = energy[2] - 2 * energy[1] + energy[0]
        return x, p, alpha_c, ratio

    return levels


def bisect_zero(evaluate, lower, upper):
    lower_value = evaluate(lower)
    assert lower_value * evaluate(upper) < 0
    for _ in range(44):
        midpoint = (lower + upper) / 2
        if lower_value * evaluate(midpoint) > 0:
            lower = midpoint
        else:
            upper = midpoint
    return (lower + upper) / 2


def design_flux_case(kinetic, size):
    levels = coupler_spectrum(size, kinetic)
    half_period = 0.5 if kinetic else 0.25
    phase_per_flux = np.pi if kinetic else 2 * np.pi

    def k_at(flux):
        x, _, alpha_c, ratio = levels(flux)
        return alpha_c - 2 * x * (ratio - 1)

    idle = half_period if kinetic else bisect_zero(k_at, 0.20, 0.30)
    x_idle, p_idle, _, _ = levels(idle)
    d = p_idle / x_idle
    work = idle + WORK_OFFSET / phase_per_flux

    def terms(flux, alpha_q):
        x, p, alpha_c, ratio = levels(flux)
        return mediated_xy_zz(x, p, d, alpha_q, alpha_c, ratio)

    j, _, b = terms(work, -0.15)
    assert b < 0
    alpha_q = 4 * j**2 / b

    def evaluate(flux):
        return terms(flux, alpha_q)[:2]

    return evaluate, levels, idle, work, d, alpha_q


STYLES = {
    "Точка покоя": ("#00694a", "o", "--"),
    "Рабочая точка": ("#a24300", "D", ":"),
    "Ноль только XY": ("#596475", "s", "-."),
}


def render(output, name, title, subtitle, x_label, limits, evaluate, marked, zz_order, *, inset=False, zz_khz=False):
    samples = np.linspace(*limits, 321)
    j, zz = np.array([evaluate(x) for x in samples]).T
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(7.8, 5.25))
    fig.subplots_adjust(left=0.15, right=0.97, top=0.75, bottom=0.13, hspace=0.12)
    fig.text(0.15, 0.937, title, fontsize=19, weight="bold", color="#18243a")
    fig.text(0.15, 0.886, subtitle, fontsize=10.5, color="#3a4b61")
    legend = []
    for kind in dict.fromkeys(label for label, _ in marked):
        color, marker, linestyle = STYLES[kind]
        points = [f"{point:.4f}".replace(".", ",") for label, point in marked if label == kind]
        label = "Рабочие точки" if len(points) > 1 else kind
        legend.append(Line2D([], [], color=color, linestyle=linestyle, marker=marker,
                             label=f"{label} · " + " / ".join(points)))
    fig.legend(handles=legend, loc="upper left", bbox_to_anchor=(0.145, 0.852),
               ncol=len(legend), frameon=False, handlelength=2.2, fontsize=10)

    xy_label = "Сила XY-связи $J$, кГц"
    zz_unit, zz_scale = ("кГц", 1e6) if zz_khz else ("Гц", 1e9)
    zz_label = rf"Сдвиг ZZ ${zz_order}$, {zz_unit}"
    for index, (axis, curve, scale, label) in enumerate(
        zip(axes, (j, zz), (1e6, zz_scale), (xy_label, zz_label))
    ):
        axis.axhline(0, color="#657487", linewidth=1)
        axis.grid(axis="y", color="#dce4ee", linewidth=0.65)
        axis.set_axisbelow(True)
        axis.plot(samples, curve * scale, color="#245885", linewidth=2)
        for kind, point in marked:
            color, marker, linestyle = STYLES[kind]
            value = evaluate(point)[index] * scale
            axis.axvline(point, color=color, linestyle=linestyle, linewidth=1, alpha=0.85)
            axis.scatter(point, value, color=color, marker=marker, s=48, zorder=5,
                         edgecolor="white", linewidth=0.8)
        axis.set_ylabel(label, fontsize=10)
        axis.set_xlim(*limits)
        axis.ticklabel_format(axis="y", style="plain", useOffset=False)
        axis.spines[["top", "right"]].set_visible(False)
        axis.spines[["left", "bottom"]].set_color("#8996a8")
        axis.tick_params(colors="#26364a", labelsize=10)

    if inset:
        zoom = axes[1].inset_axes([0.60, 0.55, 0.37, 0.42])
        zoom.axhline(0, color="#657487", linewidth=0.8)
        zoom.plot(samples, zz * 1e9, color="#245885", linewidth=1.5)
        for kind, point in marked:
            if 0.58 <= point <= 0.87:
                color, marker, linestyle = STYLES[kind]
                zoom.axvline(point, color=color, linestyle=linestyle, linewidth=0.8)
                zoom.scatter(point, evaluate(point)[1] * 1e9, color=color, marker=marker,
                             s=26, zorder=5, edgecolor="white", linewidth=0.5)
        zoom.set(xlim=(0.58, 0.87), ylim=(-15, 11), xticks=[0.6, 0.7, 0.8], yticks=[-10, 0, 10])
        zoom.tick_params(labelsize=8, length=2, pad=2)

    axes[1].set_xlabel(x_label, fontsize=11, labelpad=8)
    fig.savefig(output / name, dpi=180, facecolor="white")
    plt.close(fig)
    for label, point in marked:
        j, zz = evaluate(point)
        print(f"{name}, {label}: x={point:.10g}, J={1e6*j:.7g} kHz, ZZ={1e9*zz:.7g} Hz")


def main(output):
    for kinetic in (True, False):
        name = "kinemon" if kinetic else "rf_squid"
        title = "Симметричный кинемон" if kinetic else "Однопотенциальный rf-SQUID"
        evaluate, levels, idle, work, d, alpha_q = design_flux_case(kinetic, 30)
        higher, _, ref_idle, ref_work, _, ref_alpha_q = design_flux_case(kinetic, 42)
        limits = (0.39, 0.66) if kinetic else (0.195, 0.33)
        assert np.allclose([idle, work, alpha_q], [ref_idle, ref_work, ref_alpha_q],
                           rtol=0, atol=1e-9)
        max_one_excitation_ratio = 0
        max_two_excitation_ratio = 0
        for flux in np.linspace(*limits, 161):
            assert np.allclose(evaluate(flux), higher(flux), rtol=0, atol=1e-12)
            x, p, alpha_c, _ = levels(flux)
            max_one_excitation_ratio = max(max_one_excitation_ratio, max(np.sqrt(p), d) / x)
            two_excitation_ratio = (d + 2*p/x) / min(abs(alpha_q), abs(2*x + alpha_c))
            max_two_excitation_ratio = max(max_two_excitation_ratio, two_excitation_ratio)
        assert max_one_excitation_ratio < 0.02 and max_two_excitation_ratio < 0.03
        assert np.allclose(evaluate(idle), (0, 0), atol=1e-13)
        assert abs(evaluate(work)[0]) > 1e-7 and abs(evaluate(work)[1]) < 1e-15
        for point in (idle, work):
            assert evaluate(point - 1e-4)[1] * evaluate(point + 1e-4)[1] < 0
        print(f"{name}: d={d*1e6:.8f} kHz, alpha_q={alpha_q*1e3:.8f} MHz, "
              f"gap ratios <= {max_one_excitation_ratio:.5f}, {max_two_excitation_ratio:.5f}")
        render(output, f"xy_zz_{name}.png", title,
               "Приближение вращающейся волны · модель соседних переходов",
               r"Внешний поток $\Phi/\Phi_0$", limits, evaluate,
               [("Точка покоя", idle), ("Рабочая точка", work)], r"\zeta^{[4]}")

    def transmon(x):
        return mediated_xy_zz(x, 0.01**2, 0.000125, -0.110, -0.100, 1)[:2]

    assert abs(transmon(0.6)[0]) > 1e-6 and abs(transmon(0.6)[1]) < 1e-15
    assert abs(transmon(0.8)[0]) < 1e-15 and abs(transmon(0.8)[1]) > 1e-9
    # Check the displayed interval for all zeros.
    # After clearing denominators the Duffing ZZ numerator is polynomial in x.
    x = np.polynomial.Polynomial([0, 1])
    p, d, alpha_q, alpha_c = 0.01**2, 0.000125, -0.110, -0.100
    c = -2*x - alpha_c
    numerator = (-4 / alpha_q * (d*x - p)**2 + 4*d*p)*c + 8*p**2
    roots = sorted(root.real for root in numerator.roots()
                   if abs(root.imag) < 1e-9 and 0.20 <= root.real <= 0.89)
    assert len(roots) == 3 and abs(roots[1] - 0.6) < 1e-12
    for root in roots:
        assert abs(transmon(root)[0]) > 1e-6 and abs(transmon(root)[1]) < 1e-15
    render(output, "xy_zz_transmon.png", "Перестраиваемый трансмон связи",
           "Модель Даффинга · отрицательный ангармонизм элемента связи",
           r"Расстройка $\omega_c-\omega_q$, ГГц", (0.20, 0.89), transmon,
           [("Рабочая точка", root) for root in roots] + [("Ноль только XY", 0.8)],
           r"\zeta^{[4]}", inset=True)

    def gmon(theta_over_pi):
        cosine = np.cos(np.pi * theta_over_pi)
        j = 0.005 * cosine / (1 + 0.4 * cosine)
        # Exact within the bilinear Duffing model. Rationalized for small J.
        gap = 0.15
        return j, 8*j**2 / (np.sqrt(gap**2 + 16*j**2) + gap)

    assert np.allclose(gmon(0.5), (0, 0), atol=1e-15)
    assert all(gmon(point)[1] > 0 for point in (0.30, 0.49, 0.51, 0.70))
    render(output, "xy_zz_gmon.png", "gmon с прямой индуктивной связью",
           "Билинейная модель · точный сдвиг внутри модели",
           r"Фаза на связующем переходе $\theta/\pi$", (0.30, 0.70), gmon,
           [("Точка покоя", 0.5)], r"\zeta", zz_khz=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent)
