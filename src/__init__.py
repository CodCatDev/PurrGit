from core import test1

__version__ = "0.1.1a"

def main() -> int:
    print('TEST-BUILD-DONE')
    test1()
    input()
    return 0

if __name__ == "__main__":
    main()
