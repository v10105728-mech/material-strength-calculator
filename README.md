# 🔧 Material Strength Calculator Using Python

A beginner-friendly Python mini project for Mechanical Engineering students. The program calculates the cross-sectional area, engineering stress, engineering strain, and an apparent Young's modulus from tensile-test inputs.

## Project overview

The user enters the material name, specimen diameter, original gauge length, applied tensile force, and elongation. The program performs the calculations, displays the results, keeps a session history, and appends each calculation to `material_results.txt`.

## Engineering equations

For a circular specimen:

- Cross-sectional area: `A = πd² / 4`
- Engineering stress: `σ = F / A`
- Engineering strain: `ε = ΔL / L₀`
- Apparent Young's modulus: `E = σ / ε`

Where:

| Symbol | Meaning | Unit |
|---|---|---|
| `d` | Original specimen diameter | mm |
| `A` | Original cross-sectional area | mm² |
| `F` | Applied tensile force | N |
| `L₀` | Original gauge length | mm |
| `ΔL` | Elongation | mm |
| `σ` | Engineering stress | MPa (N/mm²) |
| `ε` | Engineering strain | Dimensionless |
| `E` | Apparent Young's modulus | MPa |

## Requirements

- Python 3
- No third-party packages are required.

## Run the program

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python material_strength_calculator.py
```

On some systems, use `python3` instead of `python`.

## Sample test

Input:

| Parameter | Value |
|---|---:|
| Material | Steel (illustrative input) |
| Diameter | 10 mm |
| Original length | 100 mm |
| Applied force | 10,000 N |
| Elongation | 0.05 mm |

Expected results (rounded):

- Area: `78.540 mm²`
- Engineering stress: `127.324 MPa`
- Engineering strain: `0.000500`
- Apparent Young's modulus: `254647.9 MPa`

These are illustrative inputs and calculated outputs, not certified experimental properties of steel.

## Python syllabus concepts demonstrated

- Variables, expressions, operators, and the `math` module
- `if`, `elif`, `else`, and `while`
- User-defined functions and return values
- Strings and formatted output
- Lists, tuples (unit conventions can be extended), and dictionaries
- File writing with `with open()`
- Exception handling with `try` and `except`

## Important engineering note

The program estimates `E = σ/ε` from one supplied data point. A reliable experimental Young's modulus should be obtained from the slope of the initial linear-elastic portion of a stress–strain curve using multiple measurements. The result is meaningful as Young's modulus only when the input point is within that linear-elastic region and the test setup is appropriate.

This is an educational calculator, not a substitute for a calibrated testing machine, laboratory procedure, or engineering design validation.

## Repository structure

```text
material-strength-calculator/
├── material_strength_calculator.py
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── docs/
│   ├── project-report.md
│   └── flowchart.md
├── sample_data/
│   └── sample_input_output.txt
└── screenshots/
    └── README.md
```

## Future improvements

- Add rectangular specimen calculations.
- Calculate Young's modulus using multiple stress–strain readings and linear regression.
- Plot stress–strain curves.
- Import experimental data from CSV files.
- Add a graphical user interface.

## Academic information

- Branch: B.E. Mechanical Engineering
- Course: Python Programming (22MES203)
- Regulation: 2022
- Project type: Individual mini project
- Level: Basic

## Author

**Veeramani M**

GitHub: https://github.com/v10105728-mech

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
