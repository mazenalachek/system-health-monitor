# System Health Monitor
A simple local window that shows CPU, RAM, and disk usage so I don't have to keep checking Task Manager.

## Screenshot
![System Health Monitor Screenshot](Screenshot.png)

## Why I Built This
During troubleshooting, I found myself constantly checking Task Manager or running terminal commands to see CPU, RAM, and disk usage. I wanted a simple, local window that shows these metrics without installing heavy software. I built this as a beginner project to practice Python threading, safe tkinter UI updates, JSON configuration, and real-time metric tracking. It helped me understand how background processes work and how to spot slowdowns before users report them.

## What It Does
- Shows CPU, RAM, and disk usage percentages in one window
- Updates every 2 seconds in the background
- Changes labels to red when usage goes above your threshold
- Lets you set custom warning levels and saves them to a file

## Tech Used
- psutil (for reading system metrics)
- tkinter (for the GUI window)
- threading (for background updates)
- json (for saving settings)
- time (for update delays)
- platform (for detecting Windows vs Linux)

## How to Run It
1. Install psutil: `pip install psutil`
2. Run the script: `python system_monitor.py`
3. Type new threshold numbers (0-100) and click "Save Config" to change when labels turn red

## What I'm Learning Next
I want to add a simple log file that saves usage history so I can look back at slowdowns. Maybe add email alerts later if a threshold stays high for too long.

## License
MIT License

Copyright (c) 2026 Mazen

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Author
Mazen | m.alachek@outlook.com
