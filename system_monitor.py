"""
System Health Monitor
A beginner-friendly GUI application to monitor CPU, RAM, and Disk usage in real-time.
"""

# Import tkinter for creating the graphical user interface
import tkinter as tk
from tkinter import messagebox

# Import threading to run the monitoring loop in the background
import threading

# Import json to read and write the configuration file
import json

# Import time to add delays in the monitoring loop
import time

# Import platform to detect the operating system
import platform

# Import psutil to get system metrics (CPU, RAM, Disk usage)
import psutil


# Global variable to control the monitoring loop
# This flag will be True while the application is running
monitoring_active = True

# Global variable to store the path to the configuration file
config_file_path = "config.json"

# Global variables to store the latest system metrics
# These are updated by the background thread and read by the GUI
current_cpu_value = 0.0
current_ram_value = 0.0
current_disk_value = 0.0


def load_config():
    """
    Load the threshold values from the config.json file.

    Returns:
        dict: A dictionary containing the threshold values for CPU, RAM, and Disk.
              If the file doesn't exist or has errors, returns default values.
    """
    # Define default threshold values
    default_config = {
        "cpu_threshold": 80,
        "ram_threshold": 80,
        "disk_threshold": 80
    }

    # Try to open and read the configuration file
    try:
        # Open the config file in read mode
        config_file = open(config_file_path, "r")

        # Parse the JSON data from the file
        config_data = json.load(config_file)

        # Close the file after reading
        config_file.close()

        # Return the loaded configuration
        return config_data

    # Handle the case where the file doesn't exist
    except FileNotFoundError:
        # Print a message to let the user know
        print("Config file not found. Using default values.")

        # Return the default configuration
        return default_config

    # Handle the case where the JSON file is corrupted
    except json.JSONDecodeError:
        # Print a message to let the user know
        print("Config file is corrupted. Using default values.")

        # Return the default configuration
        return default_config


def save_config(cpu_entry, ram_entry, disk_entry):
    """
    Save the threshold values from the GUI to the config.json file.

    Args:
        cpu_entry: The text entry widget containing the CPU threshold value
        ram_entry: The text entry widget containing the RAM threshold value
        disk_entry: The text entry widget containing the Disk threshold value
    """
    # Try to save the configuration
    try:
        # Get the text from each entry widget
        cpu_text = cpu_entry.get()
        ram_text = ram_entry.get()
        disk_text = disk_entry.get()

        # Convert the text strings to integers
        cpu_threshold = int(cpu_text)
        ram_threshold = int(ram_text)
        disk_threshold = int(disk_text)

        # Create a dictionary with the threshold values
        config_data = {
            "cpu_threshold": cpu_threshold,
            "ram_threshold": ram_threshold,
            "disk_threshold": disk_threshold
        }

        # Open the config file in write mode
        config_file = open(config_file_path, "w")

        # Write the configuration data to the file with proper formatting
        json.dump(config_data, config_file, indent=4)

        # Close the file after writing
        config_file.close()

        # Show a success message to the user
        messagebox.showinfo("Success", "Configuration saved successfully!")

        # Update the colors based on new thresholds
        update_colors()

    # Handle the case where the user enters invalid numbers
    except ValueError:
        # Show an error message to the user
        messagebox.showerror("Error", "Please enter valid numbers (0-100) for all thresholds.")

    # Handle any other errors that might occur
    except Exception as e:
        # Show an error message with the specific error
        messagebox.showerror("Error", f"Failed to save configuration: {str(e)}")


def get_disk_path():
    """
    Get the correct disk path based on the operating system.

    Returns:
        str: The disk path to use for checking disk usage.
             "C:\\" for Windows, "/" for Linux/Mac.
    """
    # Get the name of the operating system
    operating_system = platform.system()

    # Check if the OS is Windows
    if operating_system == "Windows":
        # Return the Windows path
        return "C:\\"
    else:
        # For all other systems (Linux, Mac, etc.), return Unix path
        return "/"


def update_colors():
    """
    Update the colors of the status labels based on current values and thresholds.
    Labels turn red when a value exceeds its threshold, green otherwise.
    """
    # Load the current threshold values from the config file
    config = load_config()

    # Get the threshold values from the config
    cpu_threshold = config["cpu_threshold"]
    ram_threshold = config["ram_threshold"]
    disk_threshold = config["disk_threshold"]

    # Check if CPU value exceeds threshold
    if current_cpu_value >= cpu_threshold:
        # Set CPU label to red (warning color)
        cpu_label.config(fg="red")
    else:
        # Set CPU label to green (normal color)
        cpu_label.config(fg="green")

    # Check if RAM value exceeds threshold
    if current_ram_value >= ram_threshold:
        # Set RAM label to red (warning color)
        ram_label.config(fg="red")
    else:
        # Set RAM label to green (normal color)
        ram_label.config(fg="green")

    # Check if Disk value exceeds threshold
    if current_disk_value >= disk_threshold:
        # Set Disk label to red (warning color)
        disk_label.config(fg="red")
    else:
        # Set Disk label to green (normal color)
        disk_label.config(fg="green")


def monitoring_thread():
    """
    Background thread that continuously fetches system metrics.
    This runs separately from the GUI to keep the interface responsive.
    """
    # Use the global variables that store the current metric values
    global current_cpu_value
    global current_ram_value
    global current_disk_value
    global monitoring_active

    # Loop continuously while the application is running
    while monitoring_active:
        # Try to fetch and update the system metrics
        try:
            # Get the CPU usage percentage from psutil
            # The interval=1 parameter makes it measure over 1 second
            cpu_percent = psutil.cpu_percent(interval=1)

            # Get the RAM (memory) usage from psutil
            memory_info = psutil.virtual_memory()

            # Extract the percentage of RAM used
            ram_percent = memory_info.percent

            # Get the correct disk path for this operating system
            disk_path = get_disk_path()

            # Get the disk usage information
            disk_info = psutil.disk_usage(disk_path)

            # Extract the percentage of disk used
            disk_percent = disk_info.percent

            # Update the global variables with the new values
            # The GUI will read these values and update the display
            current_cpu_value = cpu_percent
            current_ram_value = ram_percent
            current_disk_value = disk_percent

        # Handle any errors that occur while fetching metrics
        except Exception as e:
            # Print the error to the console for debugging
            print(f"Error fetching system metrics: {str(e)}")

        # Wait for 2 seconds before the next update
        # This prevents the loop from using too much CPU
        time.sleep(2)


def update_gui():
    """
    Update the GUI labels with the latest system metrics.
    This function is called every 2 seconds using tkinter's after() method.
    Using after() ensures the GUI updates happen in the main thread for safety.
    """
    # Use the global variables that store the current metric values
    global current_cpu_value
    global current_ram_value
    global current_disk_value

    # Update the CPU label with the current value
    # Format the number to show one decimal place
    cpu_text = f"CPU Usage: {current_cpu_value:.1f}%"
    cpu_label.config(text=cpu_text)

    # Update the RAM label with the current value
    # Format the number to show one decimal place
    ram_text = f"RAM Usage: {current_ram_value:.1f}%"
    ram_label.config(text=ram_text)

    # Update the Disk label with the current value
    # Format the number to show one decimal place
    disk_text = f"Disk Usage: {current_disk_value:.1f}%"
    disk_label.config(text=disk_text)

    # Check the thresholds and update label colors
    update_colors()

    # Schedule this function to run again in 2000 milliseconds (2 seconds)
    # This creates the continuous update effect
    root.after(2000, update_gui)


def setup_ui():
    """
    Create and configure all the GUI components for the application.

    Returns:
        tuple: The root window and the three entry widgets for CPU, RAM, and Disk thresholds.
    """
    # Use global variables to make label widgets accessible to other functions
    global cpu_label
    global ram_label
    global disk_label
    global root

    # Create the main application window
    root = tk.Tk()

    # Set the title of the window
    root.title("System Health Monitor")

    # Set the size of the window
    root.geometry("400x350")

    # Create a frame to hold the system status labels
    # A frame is like a container for grouping related widgets
    status_frame = tk.Frame(root)

    # Add the frame to the window with some padding
    status_frame.pack(pady=20)

    # Create the CPU usage label
    # This will display the current CPU usage percentage
    cpu_label = tk.Label(
        status_frame,           # Parent frame
        text="CPU Usage: ---",  # Initial text before first update
        font=("Arial", 14)      # Use Arial font with size 14
    )

    # Add the CPU label to the frame with vertical padding
    cpu_label.pack(pady=5)

    # Create the RAM usage label
    # This will display the current RAM usage percentage
    ram_label = tk.Label(
        status_frame,           # Parent frame
        text="RAM Usage: ---",  # Initial text before first update
        font=("Arial", 14)      # Use Arial font with size 14
    )

    # Add the RAM label to the frame with vertical padding
    ram_label.pack(pady=5)

    # Create the Disk usage label
    # This will display the current Disk usage percentage
    disk_label = tk.Label(
        status_frame,           # Parent frame
        text="Disk Usage: ---", # Initial text before first update
        font=("Arial", 14)      # Use Arial font with size 14
    )

    # Add the Disk label to the frame with vertical padding
    disk_label.pack(pady=5)

    # Create a frame to hold the configuration controls
    config_frame = tk.Frame(root)

    # Add the configuration frame to the window
    config_frame.pack(pady=20)

    # Create the CPU threshold input row
    # First, create a label to describe the input
    cpu_threshold_label = tk.Label(
        config_frame,
        text="CPU Warning Threshold (%):",
        font=("Arial", 10)
    )

    # Add the label to the frame on the left side
    cpu_threshold_label.grid(row=0, column=0, padx=5, pady=5)

    # Create an entry widget for the CPU threshold
    # This allows the user to type a number
    cpu_threshold_entry = tk.Entry(
        config_frame,
        width=10,                # Set the width of the entry box
        font=("Arial", 10)
    )

    # Add the entry to the frame on the right side
    cpu_threshold_entry.grid(row=0, column=1, padx=5, pady=5)

    # Create the RAM threshold input row
    # First, create a label to describe the input
    ram_threshold_label = tk.Label(
        config_frame,
        text="RAM Warning Threshold (%):",
        font=("Arial", 10)
    )

    # Add the label to the frame on the left side
    ram_threshold_label.grid(row=1, column=0, padx=5, pady=5)

    # Create an entry widget for the RAM threshold
    ram_threshold_entry = tk.Entry(
        config_frame,
        width=10,                # Set the width of the entry box
        font=("Arial", 10)
    )

    # Add the entry to the frame on the right side
    ram_threshold_entry.grid(row=1, column=1, padx=5, pady=5)

    # Create the Disk threshold input row
    # First, create a label to describe the input
    disk_threshold_label = tk.Label(
        config_frame,
        text="Disk Warning Threshold (%):",
        font=("Arial", 10)
    )

    # Add the label to the frame on the left side
    disk_threshold_label.grid(row=2, column=0, padx=5, pady=5)

    # Create an entry widget for the Disk threshold
    disk_threshold_entry = tk.Entry(
        config_frame,
        width=10,                # Set the width of the entry box
        font=("Arial", 10)
    )

    # Add the entry to the frame on the right side
    disk_threshold_entry.grid(row=2, column=1, padx=5, pady=5)

    # Create the Save Config button
    # This button will save the threshold values to the config file
    save_button = tk.Button(
        root,
        text="Save Config",                          # Button text
        command=lambda: save_config(                # Function to call when clicked
            cpu_threshold_entry,
            ram_threshold_entry,
            disk_threshold_entry
        ),
        font=("Arial", 12),
        bg="#4CAF50",                                # Green background color
        fg="white",                                  # White text color
        width=15                                     # Button width
    )

    # Add the button to the window with padding
    save_button.pack(pady=10)

    # Return the root window and entry widgets
    return root, cpu_threshold_entry, ram_threshold_entry, disk_threshold_entry


def main():
    """
    Main function to start the System Health Monitor application.
    This function sets up the UI, loads configuration, and starts the monitoring.
    """
    # Use the global monitoring_active variable
    global monitoring_active

    # Create the GUI and get the root window and entry widgets
    root, cpu_entry, ram_entry, disk_entry = setup_ui()

    # Load the configuration from the config file
    config = load_config()

    # Get the threshold values from the config
    cpu_threshold = config["cpu_threshold"]
    ram_threshold = config["ram_threshold"]
    disk_threshold = config["disk_threshold"]

    # Insert the loaded threshold values into the entry fields
    # Convert integers to strings for the entry widgets
    cpu_entry.insert(0, str(cpu_threshold))
    ram_entry.insert(0, str(ram_threshold))
    disk_entry.insert(0, str(disk_threshold))

    # Create and start the background monitoring thread
    # This thread runs independently and updates the global variables
    monitor_thread = threading.Thread(target=monitoring_thread)

    # Set the thread as a daemon thread
    # This means the thread will automatically close when the main application closes
    monitor_thread.daemon = True

    # Start the monitoring thread
    monitor_thread.start()

    # Start the GUI update loop
    # This calls update_gui() once, which then schedules itself repeatedly
    update_gui()

    # Start the tkinter main loop
    # This keeps the GUI window open and responsive
    # The program will stay in this loop until the window is closed
    root.mainloop()

    # When the window is closed, set the flag to stop the monitoring thread
    monitoring_active = False


# This is the standard Python entry point
# It checks if this file is being run directly (not imported)
if __name__ == "__main__":
    # Call the main function to start the application
    main()
