import logging

from src.requirements_generator import generate_functional_requirements


def main():
    logging.basicConfig(
        filename="app.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.getLogger("httpx").setLevel(logging.WARNING)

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