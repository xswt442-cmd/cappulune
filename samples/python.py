from dataclasses import dataclass

@dataclass
class Coffee:
    name: str
    shots: int = 2

    def brew(self) -> str:
        # A small syntax highlighting example.
        return f"Brewing {self.name} with {self.shots} shots"

if __name__ == "__main__":
    print(Coffee("Espresso").brew())
