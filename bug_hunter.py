import ast
import sys

def scan_code(filename):
    print("\nAI BUG HUNTER")
    print("=" * 35)

    try:
        with open(filename, "r", encoding="utf-8") as file:
            code = file.read()

        tree = ast.parse(code)
        bugs = []

        for node in ast.walk(tree):

            if isinstance(node, ast.ExceptHandler):
                if node.type is None:
                    bugs.append(
                        (node.lineno, "Bare exception detected")
                    )

            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    if node.func.id == "eval":
                        bugs.append(
                            (node.lineno, "Potentially unsafe eval()")
                        )

        print(f"\nFile scanned: {filename}")
        print(f"Issues found: {len(bugs)}")

        for line, issue in bugs:
            print(f"Line {line}: {issue}")scan_code(

        if not bugs:
            print("No basic issues detected.")

    except SyntaxError as error:
        print("Syntax error:", error)

    except FileNotFoundError:
        print("File not found.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        scan_code(sys.argv[1])
    else:
        print("Usage: python bug_hunter.py filename.py")
scan_code("sample.py")

