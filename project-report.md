# Mini Project Report
## Design and Development of a Material Strength Calculator Using Python

**Department:** Mechanical Engineering  
**Course:** Python Programming (22MES203)  
**Regulation:** 2022  
**Project type:** Individual mini project  
**Programming language:** Python 3

## 1. Abstract

This project develops a command-line Python application for calculating basic tensile properties of a circular specimen. The user enters the specimen diameter, original gauge length, applied tensile force, and elongation. The program calculates cross-sectional area, engineering stress, engineering strain, and an apparent Young's modulus. It also demonstrates session history, text-file output, and input validation.

## 2. Objectives

1. Apply Python fundamentals to a Mechanical Engineering problem.
2. Automate basic tensile-test calculations.
3. Practise functions, conditional statements, and loops.
4. Use lists and dictionaries to store calculation results.
5. Write results to a text file and handle invalid inputs.

## 3. Theory and equations

For a circular specimen, `A = πd²/4`.

Engineering stress is `σ = F/A`.

Engineering strain is `ε = ΔL/L₀`.

The single-point apparent modulus is `E = σ/ε`.

Units: force in N, dimensions in mm, area in mm², and stress/modulus in MPa.

## 4. Algorithm

1. Start the program and display the menu.
2. Ask the user to select an operation.
3. If calculation is selected, read the material name and test measurements.
4. Validate that all numeric measurements are positive.
5. Calculate the original cross-sectional area.
6. Calculate engineering stress and strain.
7. Calculate the single-point apparent modulus.
8. Display the results and append them to a text file.
9. Store the result in session history.
10. Allow the user to view history, calculate again, or exit.

## 5. Program modules

- `calculate_properties()` performs the engineering calculations.
- `display_results()` prints the results.
- `save_results()` appends results to a text file.
- `get_positive_float()` validates numeric input.
- `calculate_menu()` coordinates one calculation.
- `show_history()` displays the current session history.
- `main()` controls the application menu.

## 6. Sample input and output

Input: material Steel (illustrative), diameter 10 mm, original length 100 mm, force 10,000 N, elongation 0.05 mm.

- Area = 78.540 mm²
- Stress = 127.324 MPa
- Strain = 0.000500
- Apparent modulus = 254647.9 MPa

## 7. Python concepts

Variables, arithmetic operators, conditional statements, while loops, functions, strings, lists, dictionaries, file handling, and exception handling.

## 8. Advantages

- Simple menu-driven interface.
- Fast repeatable calculations.
- Input validation.
- Saves results for later reference.
- Connects programming fundamentals to engineering.

## 9. Limitations and engineering caution

The current version supports circular specimens and manual data entry. The modulus is estimated from one stress–strain point. For an experimental Young's modulus, use the slope of multiple measurements in the initial linear-elastic region. Results depend on the accuracy of the supplied measurements.

## 10. Future scope

Rectangular specimen support, CSV import, stress–strain graph plotting, multi-point modulus calculation, and a graphical user interface.

## 11. Conclusion

The project demonstrates how basic Python programming can automate elementary tensile-test calculations. It provides a foundation for more advanced engineering applications.

## 12. References

1. 2022 Regulation B.E. Mechanical Engineering curriculum, Python Programming (22MES203).
2. Python documentation: https://docs.python.org/3/
3. Allen B. Downey, *Think Python*, 2nd Edition, O'Reilly, 2016.
4. Yashavant Kanetkar and Aditya Kanetkar, *Let Us Python*, BPB Publications, 2019.
