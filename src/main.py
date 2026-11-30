from src.requirements_generator import generate_functional_requirements


def main():
    print("GERADOR DE REQUISITOS FUNCIONAIS")

    project_description = input(
        "\nDescreva seu projeto de software:\n"
    )

    requirements = generate_functional_requirements(project_description)

    print("\nREQUISITOS FUNCIONAIS SUGERIDOS\n")
    print(requirements)


if __name__ == "__main__":
    main()
