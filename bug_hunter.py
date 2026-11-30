import ast
import sys
import os


class BugHunter(ast.NodeVisitor):

    def __init__(self):
        self.issues = []

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                self.issues.append(
                    (node.lineno, "Use of eval() detected")
                )

        self.generic_visit(node)

    def visit_ExceptHandler(self, node):
        if node.type is None:
            self.issues.append(
                (node.lineno, "Bare except detected")
            )

        self.generic_visit(node)


def scan_code(filename):

    print("\n===== AI BUG HUNTER =====")
    print("Scanning:", filename)

    if not os.path.isfile(filename):
        print("ERROR: File not found!")
        return

    try:
        with open(filename, "r", encoding="utf-8") as file:
            code = file.read()

        tree = ast.parse(code)

        hunter = BugHunter()
        hunter.visit(tree)

        if hunter.issues:
            print("\nIssues Found:")

            for line, issue in hunter.issues:
                print(f"Line {line}: {issue}")

        else:
            print("\nNo issues found!")

    except SyntaxError as error:
        print("Syntax Error:", error)

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":

    if len(sys.argv) > 1:
        scan_code(sys.argv[1])
    else:
        scan_code("sample.py")
        
        
