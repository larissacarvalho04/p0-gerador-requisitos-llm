from src.requirements_generator import generate_functional_requirements


def main():
    print("GERADOR DE REQUISITOS FUNCIONAIS")

    project_description = input(
        "\nDescreva seu projeto de software:\n"
    )

    try:
        requirements = generate_functional_requirements(project_description)

        print("\nREQUISITOS FUNCIONAIS SUGERIDOS\n")
        print(requirements)

    except ValueError as error:
        print(f"\nEntrada inválida: {error}")

    except RuntimeError as error:
        print(f"\nNão foi possível gerar os requisitos: {error}")


if __name__ == "__main__":
    main()
