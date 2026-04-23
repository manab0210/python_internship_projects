import numpy as np

def get_matrix(name="Matrix"):
    print(f"\n--- Input for {name} ---")
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))
    print(f"Enter {rows * cols} elements separated by space:")
    elements = list(map(float, input().split()))
    
    if len(elements) != rows * cols:
        print(f"Error: Expected {rows * cols} elements, but got {len(elements)}.")
        return None
        
    return np.array(elements).reshape(rows, cols)

def display_menu():
    print("\n" + "="*30)
    print("   MATRIX OPERATIONS TOOL")
    print("="*30)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (Dot Product)")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")
    return input("\nSelect an operation (1-6): ")

def main():
    while True:
        choice = display_menu()
        
        if choice == '6':
            print("Exiting tool. Goodbye!")
            break
            
        try:
            if choice in ['1', '2', '3']:
                A = get_matrix("Matrix A")
                B = get_matrix("Matrix B")
                
                if A is None or B is None: continue

                if choice == '1':
                    print("\nResult (A + B):")
                    print(np.add(A, B))
                elif choice == '2':
                    print("\nResult (A - B):")
                    print(np.subtract(A, B))
                elif choice == '3':
                    print("\nResult (A ⋅ B):")
                    print(np.dot(A, B))

            elif choice == '4':
                A = get_matrix("Matrix")
                if A is not None:
                    print("\nOriginal Matrix:")
                    print(A)
                    print("\nTransposed Matrix:")
                    print(A.T)

            elif choice == '5':
                A = get_matrix("Matrix")
                if A is not None:
                    if A.shape[0] != A.shape[1]:
                        print("Error: Determinant requires a square matrix (e.g., 2x2, 3x3).")
                    else:
                        det = np.linalg.det(A)
                        print(f"\nDeterminant: {det:.2f}")

            else:
                print("Invalid selection. Please try again.")

        except ValueError as e:
            print(f"\nMath Error: {e}")
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    main()