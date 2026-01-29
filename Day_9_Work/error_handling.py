import logging

# Configure logging
logging.basicConfig(filename='error_log.txt', level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

try:
    input_a=int(input("Enter the first number: "))
    input_b=int(input("Enter the second number: "))
    logging.debug("Input values are: %s and %s", input_a, input_b)
    result=input_a/input_b
except ZeroDivisionError as zeroError:
    logging.error("Attempted zero division. ")
    logging.info("Error: You cannot divide by zero.")
except ValueError as valueError:
    logging.error("Invalid input type. ")
    logging.info("Error: Please enter valid integers.")
except Exception as e:
    logging.error("An unexpected error has occurred: %s", e)
    logging.info("An unexpected error occurred. Please try again.")
else:
    logging.debug("Result is : %s", result)
    logging.info("Division performed successfully. Result: %s", result)    
finally:
    print("Execution completed.")
