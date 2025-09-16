

# solving for area of a trapezoid
from pyscript import display, document


def compute_area(e):
    a = float(document.getElementById('a').value)
    b = float(document.getElementById('b').value)
    h = float(document.getElementById('h').value)
    area = ((a+b)/2*h)



    display(f'The area of a trapezoid with bases {a} and {b}, and height {h}, is {area}cm².'
)