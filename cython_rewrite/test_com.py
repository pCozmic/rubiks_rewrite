import serial
import serial.tools.list_ports
import time

from cube import *
from solver import solve
# --- Configuration ---
BAUD_RATE = 9600
# --- Identifiers for the specific Arduino ---
# Adjust these to match your specific Arduino device
TARGET_PORT_NAME = "COM6"       # Optional: Use if you know it's *always* this COM port
TARGET_DESCRIPTION = "USB-SERIAL CH340" # Part of the description string (case-insensitive check)
TARGET_VID_PID = "VID:PID=1A86:7523" # The specific Vendor ID and Product ID (case-insensitive check)

# --- Global Variable for the connection ---
serial_connection = None

# --- Port Finding Logic (Mostly unchanged) ---
def find_specific_arduino_port():
    """
    Scans available COM ports and returns the device path for the Arduino
    matching the specific VID:PID or description.
    Prints status messages to the console.
    """
    print("Scanning available ports...")
    ports = serial.tools.list_ports.comports()
    if not ports:
        print("Error: No serial ports found.")
        return None

    found_port = None
    details = ["Available ports:"]
    for port in ports:
        details.append(f"  - {port.device}: {port.description} [{port.hwid}]")
        # Case-insensitive comparison is safer
        if TARGET_VID_PID.lower() in port.hwid.lower():
            print(f"Found matching VID:PID on: {port.device}")
            found_port = port.device
            break # Found the best match (VID:PID is usually most specific)
        elif TARGET_DESCRIPTION.lower() in port.description.lower():
             if found_port is None: # Only set if we haven't found a VID:PID match yet
                found_port = port.device
                print(f"Found matching description (fallback): {port.device}")
        # Optional Strict Check by Name (less reliable if port number changes):
        # elif port.device == TARGET_PORT_NAME:
        #     if found_port is None:
        #        found_port = port.device
        #        print(f"Found matching port name (fallback): {port.device}")

    if found_port:
        print(f"Selected port: {found_port}")
        if TARGET_PORT_NAME and found_port != TARGET_PORT_NAME:
            print(f"Warning: Found matching device on {found_port}, which differs from the expected {TARGET_PORT_NAME}.")
        return found_port
    else:
        error_msg = f"Error: Could not find Arduino (Desc: '{TARGET_DESCRIPTION}' / VID:PID: '{TARGET_VID_PID}').\n" + "\n".join(details)
        print(error_msg)
        return None

# --- Serial Connection Setup ---
def setup_serial_connection():

    global serial_connection
    if serial_connection and serial_connection.is_open:
        print("Serial connection already established.")
        return True # Already connected

    target_port = find_specific_arduino_port()
    if not target_port:
        print("Setup failed: Could not find the Arduino port.")
        serial_connection = None # Ensure it's None if finding fails
        return False

    print(f"Attempting to connect to {target_port} at {BAUD_RATE} baud...")
    try:
        # Ensure any previous (potentially closed) connection object is discarded
        if serial_connection:
            try:
                serial_connection.close()
            except Exception:
                 pass # Ignore errors closing an old handle
        
        ser = serial.Serial(target_port, BAUD_RATE, timeout=1)
        # Allow time for connection stabilization / Arduino reset
        time.sleep(2)

        if ser.is_open:
            print(f"Successfully connected to {target_port}.")
            serial_connection = ser # Store the connection globally
            return True
        else:
             # This case is less common with pyserial but good to handle
             print(f"Error: Could not open serial port {target_port}, though Serial() did not raise an exception.")
             serial_connection = None
             return False

    except serial.SerialException as e:
        print(f"Error connecting to {target_port}: {e}")
        print("Is the port already open (e.g., Arduino IDE Serial Monitor)?")
        serial_connection = None # Ensure it's None on error
        return False
    except Exception as e:
        print(f"An unexpected error occurred during connection setup: {e}")
        serial_connection = None # Ensure it's None on error
        return False

# --- Send Command Function ---
def send_command(command_string):
    """
    Sends the given string over the globally stored serial connection.
    Assumes setup_serial_connection() was called successfully beforehand.
    Returns True on success, False on failure.
    """
    global serial_connection
    if not serial_connection or not serial_connection.is_open:
        print("Error: Serial connection is not established or open. Cannot send command.")
        print("Please run setup_serial_connection() first.")
        return False

    try:
        print(f"Sending: '{command_string}' to {serial_connection.port}")
        bytes_to_send = command_string.encode('utf-8') # Encode string to bytes
        bytes_sent = serial_connection.write(bytes_to_send)
        # serial_connection.flush() # Optional: ensure data is sent immediately
        print(f"Sent {bytes_sent} bytes successfully.")

        return True

    except serial.SerialException as e:
        print(f"Serial Error during send: {e}")
        print("Connection might have been lost. Consider closing and reopening.")

        return False
    except Exception as e:
        print(f"Unexpected Error during send: {e}")
        return False

def close_serial_connection():
    """
    Closes the globally stored serial connection if it's open.
    """
    global serial_connection
    if serial_connection and serial_connection.is_open:
        port_name = serial_connection.port
        print(f"Closing serial port {port_name}...")
        try:
            serial_connection.close()
            print(f"Serial port {port_name} closed.")
        except Exception as e:
            print(f"Error closing serial port {port_name}: {e}")
    elif serial_connection:
        print("Serial connection object existed but was already closed.")
    else:
        print("No active serial connection to close.")
    serial_connection = None # Clear the global variable


def send_move_sequence(ms):

    ms_str = "/"

    for move in ms:
        ms_str += str(get_face(move))
        ms_str += str(get_mod(move))

    ms_str += "/"

    send_command(ms_str)

if __name__ == "__main__":

    # 1. Setup the connection (only once)
    if setup_serial_connection():


        scramble = [U]
        ms = solve(scramble)


        send_move_sequence(ms)

        


        close_serial_connection()

    else:
        print("\n--- Failed to establish serial connection. Exiting. ---")

