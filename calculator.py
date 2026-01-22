"""
Calculator Web Application
A simple web-based calculator built with Python and Streamlit
This application performs basic arithmetic operations on two numbers
"""

import streamlit as st

# ============================================
# CALCULATION FUNCTIONS (Backend Logic)
# ============================================

def add_numbers(num1, num2):
    """
    Adds two numbers together
    
    Parameters:
        num1 (float): First number
        num2 (float): Second number
    
    Returns:
        float: Sum of num1 and num2
    """
    return num1 + num2


def subtract_numbers(num1, num2):
    """
    Subtracts the second number from the first
    
    Parameters:
        num1 (float): First number
        num2 (float): Second number
    
    Returns:
        float: Difference (num1 - num2)
    """
    return num1 - num2


def multiply_numbers(num1, num2):
    """
    Multiplies two numbers
    
    Parameters:
        num1 (float): First number
        num2 (float): Second number
    
    Returns:
        float: Product of num1 and num2
    """
    return num1 * num2


def divide_numbers(num1, num2):
    """
    Divides the first number by the second
    Handles division by zero case
    
    Parameters:
        num1 (float): Numerator
        num2 (float): Denominator
    
    Returns:
        float or str: Division result or error message
    """
    if num2 == 0:
        return "Error: Cannot divide by zero"
    else:
        return num1 / num2


def validate_input(value, field_name):
    """
    Validates if the input is a valid number
    
    Parameters:
        value (str): User input value
        field_name (str): Name of the input field for error messages
    
    Returns:
        tuple: (is_valid (bool), converted_value (float), error_message (str))
    """
    try:
        converted_value = float(value)
        return True, converted_value, ""
    except ValueError:
        error_msg = f"Invalid input for {field_name}. Please enter a numeric value."
        return False, None, error_msg


# ============================================
# MAIN APPLICATION FUNCTION
# ============================================

def main():
    """
    Main function that controls the Streamlit application flow
    Handles UI layout, user inputs, and result display
    """
    
    st.set_page_config(page_title="Calculator App", page_icon="🔢")
    

    st.title("🔢 Web Calculator Application")
    st.markdown("**A simple calculator for basic arithmetic operations**")
    st.markdown("---")
    
    # Create two columns for better layout
    
    col1, col2 = st.columns(2)
    

    with col1:
        st.subheader("Enter Numbers")
        number1_input = st.text_input("First Number:", value="0", key="num1")
        number2_input = st.text_input("Second Number:", value="0", key="num2")
    
    with col2:
        st.subheader("Select Operation")
        # Dropdown for operation selection
        operation = st.selectbox(
            "Choose an operation:",
            ("Addition", "Subtraction", "Multiplication", "Division")
        )
    
    st.markdown("---")
    
    # Validate both inputs
    is_valid1, num1, error1 = validate_input(number1_input, "First Number")
    is_valid2, num2, error2 = validate_input(number2_input, "Second Number")
    
    # Check if both inputs are valid
    if is_valid1 and is_valid2:
        
        if operation == "Addition":
            result = add_numbers(num1, num2)
            operation_symbol = "+"
        elif operation == "Subtraction":
            result = subtract_numbers(num1, num2)
            operation_symbol = "-"
        elif operation == "Multiplication":
            result = multiply_numbers(num1, num2)
            operation_symbol = "×"
        else:  
            result = divide_numbers(num1, num2)
            operation_symbol = "÷"
        
        st.subheader("Result:")
        
        # Check if result is an error message (for division by zero)
        if isinstance(result, str):
            st.error(result)
        else:
            # Display calculation in a formatted way
            st.success(f"{num1} {operation_symbol} {num2} = **{result}**")
            
            # Show result in a metric for better visibility
            st.metric(label="Calculated Value", value=f"{result:.4f}")
    
    else:
        if not is_valid1:
            st.error(error1)
        if not is_valid2:
            st.error(error2)
    
    st.markdown("---")
    st.markdown("*Developed by [Hamza Asif] - PF Bonus Project*")
    st.caption("Built with Python & Streamlit")


if __name__ == "__main__":
    main()