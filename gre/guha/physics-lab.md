# GRE Physics · 实验方法 · Laboratory Methods

[返回题库](README.md) · [LAB01](#lab01) · [LAB11](#lab11) · [LAB21](#lab21) · [LAB31](#lab31) · [LAB41](#lab41) · [LAB51](#lab51)

题号沿用上游。每题先作答，再展开解析。

## LAB01

单选

The standard error of the mean of N independent measurements, each with standard deviation σ, is

A. σ√N

B. σ/√N

C. σ/N

D. σ/N²

E. σ

<details>
<summary>参考答案与解析</summary>

**B. σ/√N**

Averaging N independent values reduces random error by √N.

To halve the error, take four times as many measurements.

</details>

## LAB02

单选

Two independent quantities have uncertainties 3 and 4 (same units). The uncertainty in their sum is

A. 1

B. 3.5

C. 5

D. 7

E. 12

<details>
<summary>参考答案与解析</summary>

**C. 5**

Add in quadrature: √(3² + 4²) = 5.

Independent errors add in quadrature, not linearly.

</details>

## LAB03

单选

Two independent quantities x and y have relative uncertainties 3% and 4%. The relative uncertainty in their product xy is

A. 1%

B. 3.5%

C. 5%

D. 7%

E. 12%

<details>
<summary>参考答案与解析</summary>

**C. 5%**

For products and quotients, relative errors add in quadrature: √(9 + 16) = 5%.

Sums: absolute errors in quadrature. Products: relative errors in quadrature.

</details>

## LAB04

单选

A quantity x has a relative uncertainty of 2%. The relative uncertainty in x³ is

A. 2%

B. 3.5%

C. 6%

D. 8%

E. 0.67%

<details>
<summary>参考答案与解析</summary>

**C. 6%**

For z = xⁿ, δz/z = |n| δx/x = 3 × 2% = 6%.

Not quadrature here: the three factors are the same measurement (fully correlated).

</details>

## LAB05

单选

A detector records 100 counts in a fixed time. The fractional statistical uncertainty is about

A. 1%

B. 3%

C. 10%

D. 30%

E. 100%

<details>
<summary>参考答案与解析</summary>

**C. 10%**

Poisson: σ = √N = 10, so 10/100 = 10%.

Fractional error of a count is 1/√N.

</details>

## LAB06

单选

How many counts are needed for a counting measurement to have a statistical uncertainty of 1%?

A. 100

B. 1000

C. 10 000

D. 100 000

E. 1 000 000

<details>
<summary>参考答案与解析</summary>

**C. 10 000**

1/√N = 0.01 gives N = 10⁴.

Precision improves slowly: ten times better needs 100 times more counts.

</details>

## LAB07

单选

A measurement gives 400 counts with a source present and 100 counts (same time) with the source removed. The net source counts and uncertainty are about

A. 300 ± 10

B. 300 ± 17

C. 300 ± 22

D. 300 ± 30

E. 300 ± 50

<details>
<summary>参考答案与解析</summary>

**C. 300 ± 22**

σ = √(400 + 100) = √500 ≈ 22.

Subtracting background ADDS its variance.

</details>

## LAB08

单选

For a normal (Gaussian) distribution, the fraction of measurements within one standard deviation of the mean is about

A. 50%

B. 68%

C. 90%

D. 95%

E. 99.7%

<details>
<summary>参考答案与解析</summary>

**B. 68%**

±1σ: 68%; ±2σ: 95%; ±3σ: 99.7%.

Learn 68-95-99.7.

</details>

## LAB09

单选

For a Gaussian distribution, about what fraction of values lie more than 2σ from the mean?

A. 0.3%

B. 5%

C. 16%

D. 32%

E. 50%

<details>
<summary>参考答案与解析</summary>

**B. 5%**

95% lie within 2σ, so 5% lie outside (2.5% on each side).

A 2σ discrepancy happens by chance about 1 time in 20.

</details>

## LAB10

单选

Which kind of error is NOT reduced by averaging many repeated measurements?

A. Systematic error

B. Random error

C. Reading noise

D. Statistical error

E. Counting error

<details>
<summary>参考答案与解析</summary>

**A. Systematic error**

A systematic error shifts every measurement the same way, so averaging keeps it.

Reduce systematic errors by calibration or a different method.

</details>

## LAB11

单选

A set of measurements is tightly clustered but far from the true value. The measurements are

A. accurate but not precise

B. accurate and precise

C. neither

D. precise but not accurate

E. unbiased

<details>
<summary>参考答案与解析</summary>

**D. precise but not accurate**

Precision: small spread. Accuracy: close to the true value.

Tight cluster off-target suggests a systematic error.

</details>

## LAB12

单选

The product 2.0 × 3.14159, written with the correct number of significant figures, is

A. 6

B. 6.3

C. 6.28

D. 6.283

E. 6.28318

<details>
<summary>参考答案与解析</summary>

**B. 6.3**

2.0 has two significant figures, so the result has two: 6.3.

Products keep the smallest number of significant figures.

</details>

## LAB13

单选

When combining independent measurements of the same quantity with different uncertainties σᵢ, the best (weighted) mean uses weights proportional to

A. σᵢ²

B. equal weights

C. 1/σᵢ²

D. 1/σᵢ

E. σᵢ

<details>
<summary>参考答案与解析</summary>

**C. 1/σᵢ²**

w = 1/σ²; the combined uncertainty is 1/√(Σ1/σᵢ²).

More precise measurements count more.

</details>

## LAB14

单选

A model fitted to data gives a reduced chi-squared (χ²/degrees of freedom) of about 1. This suggests

A. the fit is consistent with the data and the error bars are reasonable

B. the errors are underestimated

C. the errors are overestimated

D. the model is wrong

E. there are too few data points

<details>
<summary>参考答案与解析</summary>

**A. the fit is consistent with the data and the error bars are reasonable**

χ²_ν ≈ 1: deviations match the stated errors. ≫ 1: poor fit or underestimated errors. ≪ 1: overestimated errors.

χ²_ν much less than 1 is also suspicious.

</details>

## LAB15

单选

The method of least squares fits a model by minimizing

A. the number of data points

B. the largest residual

C. the slope

D. the sum of the residuals

E. the sum of the squared residuals (weighted by 1/σ²)

<details>
<summary>参考答案与解析</summary>

**E. the sum of the squared residuals (weighted by 1/σ²)**

χ² = Σ(yᵢ − f(xᵢ))²/σᵢ² is minimized.

For Gaussian errors this is the maximum-likelihood fit.

</details>

## LAB16

单选

Data following y = Axⁿ appear as a straight line when plotted as

A. y vs ln x

B. ln y vs x

C. y vs x

D. 1/y vs x

E. ln y vs ln x

<details>
<summary>参考答案与解析</summary>

**E. ln y vs ln x**

ln y = ln A + n ln x; the slope is n.

Log-log plots reveal power laws.

</details>

## LAB17

单选

Data following y = A e^(−bt) appear as a straight line when plotted as

A. ln y vs t

B. y vs ln t

C. √y vs t

D. y vs t

E. ln y vs ln t

<details>
<summary>参考答案与解析</summary>

**A. ln y vs t**

ln y = ln A − bt; slope −b.

Semi-log plots reveal exponentials (decay, charging).

</details>

## LAB18

单选

An oscilloscope is mainly used to display

A. current versus frequency only

B. voltage as a function of time

C. resistance versus temperature

D. magnetic field strength

E. mass

<details>
<summary>参考答案与解析</summary>

**B. voltage as a function of time**

It plots an input voltage against time (or against another voltage in X-Y mode).

Use it to read amplitudes, periods and phase differences.

</details>

## LAB19

单选

An ideal voltmeter and an ideal ammeter should have internal resistances of

A. equal to the circuit resistance

B. infinite and zero

C. zero and infinite

D. both infinite

E. both zero

<details>
<summary>参考答案与解析</summary>

**B. infinite and zero**

A voltmeter (in parallel) must draw no current; an ammeter (in series) must add no resistance.

Non-ideal meters disturb the circuit they measure.

</details>

## LAB20

单选

A Wheatstone bridge with resistors R₁, R₂ in one arm and R₃, R₄ in the other is balanced (no current through the galvanometer) when

A. R₁ − R₂ = R₃ − R₄

B. R₁R₂ = R₃R₄

C. R₁/R₂ = R₃/R₄

D. R₁ = R₄

E. R₁ + R₂ = R₃ + R₄

<details>
<summary>参考答案与解析</summary>

**C. R₁/R₂ = R₃/R₄**

Equal voltage division in both arms: R₁/R₂ = R₃/R₄.

Balance measurements do not depend on the battery voltage.

</details>

## LAB21

单选

A lock-in amplifier is used to

A. store data

B. amplify DC voltages only

C. measure resistance

D. generate high voltage

E. extract a weak signal at a known reference frequency from large noise

<details>
<summary>参考答案与解析</summary>

**E. extract a weak signal at a known reference frequency from large noise**

It multiplies the signal by the reference and low-pass filters, rejecting noise at other frequencies.

Typical use: chop a light beam and detect at the chopper frequency.

</details>

## LAB22

单选

Which detector is best suited to counting single photons of visible light?

A. Ammeter

B. Thermocouple

C. Bolometer

D. Photomultiplier tube

E. Geiger counter

<details>
<summary>参考答案与解析</summary>

**D. Photomultiplier tube**

A photocathode releases an electron, and a dynode chain multiplies it about 10⁶ times.

Geiger counters are for ionizing radiation.

</details>

## LAB23

单选

A Geiger counter with dead time τ records m counts per second. The true count rate n is approximately

A. m/(1 − mτ)

B. m/τ

C. m(1 − mτ)

D. mτ

E. m + τ

<details>
<summary>参考答案与解析</summary>

**A. m/(1 − mτ)**

Live fraction = 1 − mτ, so n = m/(1 − mτ).

At high rates the counter misses events; the correction grows.

</details>

## LAB24

单选

A thermocouple measures temperature by means of

A. a change in capacitance

B. infrared emission

C. a change in resistance

D. the voltage produced at a junction of two different metals (Seebeck effect)

E. thermal expansion

<details>
<summary>参考答案与解析</summary>

**D. the voltage produced at a junction of two different metals (Seebeck effect)**

The Seebeck voltage depends on the temperature difference between two junctions.

Platinum resistance thermometers use resistance instead.

</details>

## LAB25

单选

To digitize a signal containing frequencies up to 10 kHz without aliasing, the sampling rate must be greater than

A. 5 kHz

B. 10 kHz

C. 20 kHz

D. 100 kHz

E. 1 MHz

<details>
<summary>参考答案与解析</summary>

**C. 20 kHz**

Nyquist: sample at more than twice the highest frequency.

CD audio samples at 44.1 kHz for 20 kHz hearing.

</details>

## LAB26

单选

An RC low-pass filter has a cutoff (−3 dB) frequency of

A. √(RC)

B. 2πRC

C. 1/(RC)

D. 1/(2πRC)

E. RC

<details>
<summary>参考答案与解析</summary>

**D. 1/(2πRC)**

f_c = 1/(2πRC) (angular frequency 1/RC).

Watch the 2π between f and ω.

</details>

## LAB27

单选

A capacitor in series with the signal and a resistor to ground form a

A. high-pass filter

B. voltage regulator

C. band-stop filter

D. rectifier

E. low-pass filter

<details>
<summary>参考答案与解析</summary>

**A. high-pass filter**

The capacitor blocks DC and low frequencies; high frequencies pass.

Swap the positions to get a low-pass filter.

</details>

## LAB28

单选

An ideal inverting op-amp amplifier has input resistor R_in and feedback resistor R_f. Its voltage gain is

A. −R_f/R_in

B. 1 + R_f/R_in

C. R_f/R_in

D. −R_in/R_f

E. R_in R_f

<details>
<summary>参考答案与解析</summary>

**A. −R_f/R_in**

Virtual ground at the inverting input: V_in/R_in = −V_out/R_f.

Non-inverting gain is 1 + R_f/R_in.

</details>

## LAB29

单选

The Johnson (thermal) noise voltage across a resistor R at temperature T in bandwidth Δf is

A. 4kTRΔf

B. √(4kTRΔf)

C. kT/R

D. √(2eIΔf)

E. R Δf

<details>
<summary>参考答案与解析</summary>

**B. √(4kTRΔf)**

V_rms = √(4kTRΔf).

Shot noise is √(2eIΔf) for a current.

</details>

## LAB30

单选

Averaging N repeated traces of a signal with random noise improves the signal-to-noise ratio by a factor of

A. √N

B. 1

C. N

D. ln N

E. N²

<details>
<summary>参考答案与解析</summary>

**A. √N**

Signal adds as N, random noise as √N, so SNR grows as √N.

100 averages give 10 times better SNR.

</details>

## LAB31

单选

A common detector for measuring gamma-ray energies is

A. a Michelson interferometer

B. a bolometer at room temperature

C. a voltmeter

D. a mercury thermometer

E. a NaI(Tl) scintillator with a photomultiplier

<details>
<summary>参考答案与解析</summary>

**E. a NaI(Tl) scintillator with a photomultiplier**

Gamma rays produce light flashes in the crystal proportional to energy; high-purity germanium gives even better resolution.

Geiger counters count but do not measure energy.

</details>

## LAB32

单选

In a bubble chamber placed in a magnetic field, the momentum of a charged particle is determined from

A. its time of flight only

B. the radius of curvature of its track

C. the chamber temperature

D. the track's brightness

E. the number of bubbles

<details>
<summary>参考答案与解析</summary>

**B. the radius of curvature of its track**

p = qBr: measure r and B.

The direction of curvature gives the sign of the charge.

</details>

## LAB33

单选

Two independent measurements x = 5.0 ± 0.3 and y = 2.0 ± 0.4 are subtracted. The uncertainty in x − y is

A. 0.1

B. 0.35

C. 0.5

D. 0.7

E. 1.2

<details>
<summary>参考答案与解析</summary>

**C. 0.5**

√(0.3² + 0.4²) = 0.5.

Uncertainties add in quadrature for differences too, never subtract.

</details>

## LAB34

单选

g is found from a pendulum using g = 4π²L/T². If L has negligible error and T has a 1% error, the error in g is about

A. 0.5%

B. 1%

C. 2%

D. 4%

E. 4π²%

<details>
<summary>参考答案与解析</summary>

**C. 2%**

g ∝ T^(−2), so δg/g = 2δT/T = 2%.

Measure many periods together to reduce δT/T.

</details>

## LAB35

单选

Systematic errors in an instrument are best reduced by

A. averaging

B. rounding the results

C. using more significant figures

D. taking more data

E. calibrating against a known standard

<details>
<summary>参考答案与解析</summary>

**E. calibrating against a known standard**

Calibration corrects offsets and scale errors.

Averaging only reduces random error.

</details>

## LAB36

单选

The sample standard deviation of N measurements uses a denominator of N − 1 instead of N because

A. measurements are correlated

B. of systematic error

C. N − 1 is easier to compute

D. it makes the result smaller

E. one degree of freedom is used to compute the sample mean

<details>
<summary>参考答案与解析</summary>

**E. one degree of freedom is used to compute the sample mean**

Deviations are measured from the sample mean, which is fitted to the data; N − 1 gives an unbiased variance estimate.

For large N the difference is negligible.

</details>

## LAB37

单选

A student measures g = 9.7 ± 0.2 m/s². Compared with the accepted 9.81 m/s², the result is

A. consistent only if the error is zero

B. exactly correct

C. wrong by 10%

D. inconsistent at more than 3σ

E. consistent, differing by about 0.55σ

<details>
<summary>参考答案与解析</summary>

**E. consistent, differing by about 0.55σ**

(9.81 − 9.7)/0.2 = 0.55σ, well within the error.

Express disagreements in units of the uncertainty.

</details>

## LAB38

单选

A ruler is marked in millimeters. A reasonable reading uncertainty for a single length measurement is about

A. 0.01 mm

B. 0.05 mm

C. 0.5 mm

D. 5 mm

E. 1 cm

<details>
<summary>参考答案与解析</summary>

**C. 0.5 mm**

About half the smallest division.

A vernier caliper improves this to about 0.02 to 0.1 mm.

</details>

## LAB39

单选

By dimensional analysis, the period of a simple pendulum (length L, mass m, gravity g) must be proportional to

A. mL/g

B. √(L/g)

C. √(mL/g)

D. √(Lg)

E. √(g/L)

<details>
<summary>参考答案与解析</summary>

**B. √(L/g)**

Only √(L/g) has units of time; m cannot appear because no other quantity contains kg.

Dimensional analysis quickly eliminates wrong answers.

</details>

## LAB40

单选

To determine the slope of a straight-line relationship most precisely with a fixed number of points, the x-values should be

A. all equal

B. only negative

C. chosen randomly in a tiny range

D. all clustered near the middle

E. spread as widely as possible over the range

<details>
<summary>参考答案与解析</summary>

**E. spread as widely as possible over the range**

Slope uncertainty ∝ 1/√(Σ(xᵢ − x̄)²), so a wide spread reduces it.

A lever arm: wider spread pins the slope down better.

</details>

## LAB41

单选

For a Poisson process with mean μ counts per interval, the probability of observing zero counts in an interval is

A. 1/μ

B. 1 − μ

C. 0

D. μ

E. e^(−μ)

<details>
<summary>参考答案与解析</summary>

**E. e^(−μ)**

P(k) = μᵏe^(−μ)/k!; P(0) = e^(−μ).

For μ = 1, P(0) ≈ 37%.

</details>

## LAB42

单选

Requiring signals in two detectors within a short time window (coincidence counting) mainly serves to

A. increase the count rate

B. measure resistance

C. calibrate the clock

D. increase the dead time

E. reject random background events

<details>
<summary>参考答案与解析</summary>

**E. reject random background events**

Real events (for example, a particle crossing both) produce near-simultaneous signals; random noise rarely does.

Accidental coincidence rate ≈ 2τR₁R₂.

</details>

## LAB43

单选

A noise signal at exactly 60 Hz (or 50 Hz in some countries) in a sensitive measurement most likely comes from

A. cosmic rays

B. power-line pickup or ground loops

C. thermal noise

D. shot noise

E. quantum fluctuations

<details>
<summary>参考答案与解析</summary>

**B. power-line pickup or ground loops**

Mains frequency interference couples in through ground loops and nearby wiring.

Fix with shielding, twisted pairs, single-point grounding.

</details>

## LAB44

单选

A fast pulse travels down a 50 Ω coaxial cable terminated with a 50 Ω resistor. The reflected pulse is

A. equal in size and inverted

B. zero

C. twice as large

D. half as large and inverted

E. equal in size and upright

<details>
<summary>参考答案与解析</summary>

**B. zero**

Reflection coefficient Γ = (Z_L − Z₀)/(Z_L + Z₀) = 0 for a matched load.

Open end: Γ = +1. Short: Γ = −1.

</details>

## LAB45

单选

In a Poisson-distributed count measurement, the variance equals

A. one

B. the mean

C. the square root of the mean

D. the square of the mean

E. zero

<details>
<summary>参考答案与解析</summary>

**B. the mean**

For a Poisson distribution, σ² = μ.

That is why σ = √N for counts.

</details>

## LAB46

单选

A digital voltmeter reads 1.234 V on its 2 V range. The display resolution limits the precision to about

A. ±0.001 V

B. ±0.000001 V

C. ±0.1 V

D. ±0.01 V

E. ±1 V

<details>
<summary>参考答案与解析</summary>

**A. ±0.001 V**

The last digit is in millivolts, so resolution is about ±1 mV (the accuracy specification may be worse).

Resolution (smallest step) is not the same as accuracy.

</details>

## LAB47

单选

A measured quantity f = x/y with x = 10.0 ± 0.1 and y = 5.0 ± 0.2. The uncertainty in f is about

A. 0.02

B. 0.04

C. 0.08

D. 0.12

E. 0.3

<details>
<summary>参考答案与解析</summary>

**C. 0.08**

Relative errors 1% and 4%: total √(1 + 16)% ≈ 4.1%. f = 2.0, so δf ≈ 0.08.

The larger relative error dominates.

</details>

## LAB48

单选

In a radioactive decay experiment, counts per minute are recorded over time. The best way to extract the half-life is to

A. fit a straight line to ln(counts) versus time, accounting for background

B. assume the half-life equals the measurement time

C. use only the first measurement

D. take the arithmetic mean of all counts

E. plot counts versus ln(time)

<details>
<summary>参考答案与解析</summary>

**A. fit a straight line to ln(counts) versus time, accounting for background**

After subtracting background, ln(N) = ln(N₀) − λt; T½ = ln 2/λ.

Weight each point by its Poisson uncertainty for the best fit.

</details>

## LAB49

单选

A bolometer detects radiation by measuring

A. interference fringes

B. ionization of a gas

C. the Hall voltage

D. the temperature rise of an absorber (through its resistance)

E. the photoelectric current

<details>
<summary>参考答案与解析</summary>

**D. the temperature rise of an absorber (through its resistance)**

Absorbed power heats a sensitive element whose resistance changes.

Bolometers work over very broad wavelength ranges (including far-infrared and mm, as in CMB experiments).

</details>

## LAB50

单选

An experiment measures a rate R from N counts in time t. Doubling the counting time, everything else equal, reduces the fractional uncertainty of R by a factor of

A. 1

B. √2

C. 2

D. 4

E. 2√2

<details>
<summary>参考答案与解析</summary>

**B. √2**

N doubles, so 1/√N falls by √2.

Time to reach a target precision grows as 1/(precision)².

</details>

## LAB51

单选

Which instrument would you use to measure a very small current of a few picoamperes?

A. An electrometer (or picoammeter)

B. A Wheatstone bridge

C. A thermocouple

D. A standard analog ammeter

E. An oscilloscope without amplifier

<details>
<summary>参考答案与解析</summary>

**A. An electrometer (or picoammeter)**

Electrometers have extremely high input impedance and low leakage.

Use guarded, well-shielded cables at such low currents.

</details>
