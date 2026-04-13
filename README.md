# Phase 01: Model Validation via Benchmark Intercomparison

**Author:** Clément DAROUSSIN  
**Date:** April 11, 2026  
**Project:** Preliminary V&V (Verification & Validation) Phase  
**Tools:** OpenMC 14.3.0 | JEFF-3.3 Nuclear Data Library (Continuous Energy)

---

## 🎯 Executive Summary & Objectives
This initial study phase is dedicated to the **methodological validation** of our neutronic model. Before exploring innovative fuel cycles, it is critical to ensure that our simulation environment (OpenMC + JEFF-3.3) accurately reproduces industry standards.

The primary objective is to perform a **Benchmark Intercomparison** based on the UOX reference case from *JEFF Report 15*. By comparing our results (infinite multiplication factor, neutron balances) against established codes such as MCNP and TRIPOLI, we establish the reliability and precision of our model.

Once validated, this model serves as a robust foundation for:
1. **Comparative analysis** of advanced fuels like Uranium-Thorium Nitride (**UN-ThN**).
2. **Performance evaluation** of new cladding materials.
3. **Sensitivity studies** on complex industrial geometries.

---

## 🛠 Technical Specifications
* **Geometry:** 2D Square Unit Pincell (Reflective Boundary Conditions).
* **Fuel:** UOX ($UO_2$) at 293.6 K.
* **Cladding:** Natural Zirconium (Solid contact, no gap).
* **Moderator:** Light Water ($H_2O$) with $S(\alpha, \beta)$ thermal scattering laws.

### Simulation Statistics
To achieve a statistical precision of $\approx 30$ pcm, the simulation was configured with:
* **Particles per batch:** 50,000
* **Active batches:** 200
* **Inactive batches:** 24
* **Total Histories:** 11.2 Million

---

## 📊 Key Results

### 1. Criticality Validation ($k_{\infty}$)
Our model shows excellent agreement with continuous-energy Monte Carlo codes.

| Case | Code / Library | $k_{\infty}$ (293 K) | Diff. vs OpenMC (pcm) |
| :--- | :--- | :---: | :---: |
| Reference | MCNP-4B / JEF-2.2 | 1.38979 | -71 |
| Reference | TRIPOLI-4 / JEF-2.2 | 1.38997 | -84 |
| **Current Study** | **OpenMC / JEFF-3.3** | **1.38880** | **Ref** |

**Conclusion:** The global mean absolute error remains $\approx 100$ pcm, which is remarkably low considering the evolution of nuclear data libraries over the last 30 years.

### 2. Spectral Analysis
The neutron flux spectrum per unit lethargy was analyzed to detect modeling biases. The lethargy-normalized thermal peak was identified at **0.065464 eV**, showing a **0.62%** agreement with validated tutorial benchmarks.

---

## 🔬 Nuclear Data Evolution: JEF-2.2 vs JEFF-3.3
The observed minor discrepancies in the fast energy range (Group 1) are attributed to physical re-evaluations in the **JEFF-3.3** library rather than numerical errors:
* **Oxygen-16:** Lower radiative capture cross-section in JEFF-3.3 improving neutron economy.
* **Thermal Scattering:** Improved $S(\alpha, \beta)$ for Hydrogen in water.
* **Zirconium:** Better isolation of isotopic resonances ($^{90}Zr$, $^{91}Zr$).

---

## 📁 Repository Structure
* `Benchmark_pincell_validation.ipynb`: Main OpenMC simulation and post-processing script.
* `results/`: Contains spectral plots and neutron balance data.
* `.gitignore`: Configured to exclude heavy binary outputs (*.h5, *.xml).

**Status: Phase 01 Validated. Ready for Phase 02 (Advanced Fuels).**
