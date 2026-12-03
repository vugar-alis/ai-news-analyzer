from database.base import Base
from models import Article  # noqa: F401


def main() -> None:
    print("Registered tables:", list(Base.metadata.tables.keys()))


if __name__ == "__main__":
    main()
