"""Jarvondis CLI entry point."""

from jarvondis import Jarvondis
from runtime.panther_surface import PantherSurface


def main() -> None:
    """Run the local Panther-OS command surface."""

    jarvondis = Jarvondis()
    surface = PantherSurface(jarvondis)

    jarvondis.initialize()
    print("\n🔵 Panther-OS Command Surface online.")
    print("Type 'exit' or 'quit' to close.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ("exit", "quit"):
                print("🟣 Panther-OS shutting down. Safe travels, Captain.")
                break

            if not user_input:
                continue

            response = surface.execute(user_input)
            print(f"Panther-OS: {response}\n")
        except KeyboardInterrupt:
            print("\n🟣 Interrupted. Panther-OS powering down.")
            break
        except Exception as exc:
            print(f"⚠️ Error: {exc}")


if __name__ == "__main__":
    main()
