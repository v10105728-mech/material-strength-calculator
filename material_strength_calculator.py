"""
Material Strength Calculator
A beginner-friendly Mechanical Engineering mini project.

Calculates:
- Cross-sectional area of a circular specimen
- Engineering stress
- Engineering strain
- Apparent Young's modulus from one supplied stress-strain point

Units:
- Diameter, length, elongation: mm
- Force: N
- Area: mm^2
- Stress and modulus: MPa (N/mm^2)
"""

import math


def calculate_properties(diameter, original_length, force, elongation):
    """Return area, engineering stress, strain, and apparent modulus."""
    area = math.pi * diameter ** 2 / 4
    stress = force / area
    strain = elongation / original_length

    if strain <= 0:
        raise ValueError("Elongation must be greater than zero.")

    youngs_modulus = stress / strain
    return area, stress, strain, youngs_modulus


def display_results(material, area, stress, strain, youngs_modulus):
    """Print calculated properties in a readable format."""
    print("\n========== CALCULATION RESULTS ==========")
    print(f"Material: {material}")
    print(f"Cross-sectional Area: {area:.3f} mm^2")
    print(f"Engineering Stress: {stress:.3f} MPa")
    print(f"Engineering Strain: {strain:.6f}")
    print(f"Apparent Young's Modulus: {youngs_modulus:.3f} MPa")
    print("=========================================")


def save_results(result, filename="material_results.txt"):
    """Append one calculation to a text file."""
    with open(filename, "a", encoding="utf-8") as file:
        file.write("\nMATERIAL STRENGTH CALCULATOR\n")
        file.write(f"Material: {result['material']}\n")
        file.write(f"Diameter: {result['diameter']:.3f} mm\n")
        file.write(f"Original length: {result['original_length']:.3f} mm\n")
        file.write(f"Applied force: {result['force']:.3f} N\n")
        file.write(f"Elongation: {result['elongation']:.6f} mm\n")
        file.write(f"Area: {result['area']:.3f} mm^2\n")
        file.write(f"Stress: {result['stress']:.3f} MPa\n")
        file.write(f"Strain: {result['strain']:.6f}\n")
        file.write(
            f"Apparent Young's modulus: "
            f"{result['youngs_modulus']:.3f} MPa\n"
        )
        file.write("-" * 40 + "\n")


def get_positive_float(prompt):
    """Read a positive numeric value from the user."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a value greater than zero.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_menu(history):
    """Collect test data, calculate properties, and save the result."""
    material = input("Enter material name: ").strip()
    if not material:
        print("Material name cannot be empty.")
        return

    diameter = get_positive_float("Enter specimen diameter (mm): ")
    original_length = get_positive_float("Enter original length (mm): ")
    force = get_positive_float("Enter applied tensile force (N): ")
    elongation = get_positive_float("Enter elongation (mm): ")

    area, stress, strain, modulus = calculate_properties(
        diameter, original_length, force, elongation
    )

    result = {
        "material": material,
        "diameter": diameter,
        "original_length": original_length,
        "force": force,
        "elongation": elongation,
        "area": area,
        "stress": stress,
        "strain": strain,
        "youngs_modulus": modulus,
    }

    history.append(result)
    display_results(material, area, stress, strain, modulus)

    try:
        save_results(result)
        print("Results saved to material_results.txt")
    except OSError as error:
        print(f"Could not save results: {error}")


def show_history(history):
    """Display calculations made during the current program session."""
    if not history:
        print("\nNo calculations have been made in this session.")
        return

    print("\n========== SESSION HISTORY ==========")
    for number, item in enumerate(history, start=1):
        print(
            f"{number}. {item['material']} | "
            f"Stress: {item['stress']:.3f} MPa | "
            f"Strain: {item['strain']:.6f}"
        )


def main():
    """Run the application menu."""
    history = []

    print("=" * 43)
    print("       MATERIAL STRENGTH CALCULATOR")
    print("=" * 43)

    while True:
        print("\n1. Calculate material properties")
        print("2. View session history")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice (1-3): "))

            if choice == 1:
                calculate_menu(history)
            elif choice == 2:
                show_history(history)
            elif choice == 3:
                print("Thank you for using the calculator!")
                break
            else:
                print("Please choose 1, 2, or 3.")

        except ValueError:
            print("Invalid menu choice. Enter 1, 2, or 3.")
        except ZeroDivisionError:
            print("Calculation error: division by zero.")
        except KeyboardInterrupt:
            print("\nProgram stopped by user.")
            break


if __name__ == "__main__":
    main()
