# main.py
from calculator import calculate
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid! Please enter a number.")
def get_operator():
    valid = ['+','-','*','/','**','%']
    while True:
        op = input(f"Operator {valid}: ").strip()
        if op in valid:
            return op
        print(f"Invalid! Choose from {valid}")

def main():
    history = []
    print('=== PyLab Calculator ===')
    
    while True:
        print('\n1. Calculate')
        print('2. View History')
        print('3. Clear History')
        print('4. Exit')
        
        choice = input('\nChoice: ').strip()
        
        if choice == '1':
            a = get_number('First number: ')
            op = get_operator()
            b = get_number('Second number: ')
            
            try:
                result = calculate(a, op, b)
                entry = f'{a} {op} {b} = {result}'
                history.append(entry)
                print(f'Result: {result}')
            except ValueError as e:
                print(f'Error: {e}')
        
        elif choice == '2':
            if not history:
                print('No history yet!')
            else:
                print('\n--- History ---')
                for i, h in enumerate(history, 1):
                    print(f'{i}. {h}')
        
        elif choice == '3':
            history.clear()
            print('History cleared!')
        
        elif choice == '4':
            print('Goodbye!')
            break
        
        else:
            print('Invalid choice!')

if __name__ == '__main__':
    main()