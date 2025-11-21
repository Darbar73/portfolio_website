# Flask Portfolio Application

## Project Overview
This repository contains the source code for a personal portfolio website developed as part of the Elevate Labs Python Developer Internship (Task 6). The application is built using the Flask web framework and demonstrates fundamental web development concepts including server-side routing, Jinja2 template rendering, and static file management.

## Features
* *Dynamic Routing:* Implements Flask routes to serve different pages.
* *Template Rendering:* Utilizes Jinja2 to render HTML templates dynamically with Python data.
* *Form Handling:* Includes a contact form that processes user input via POST requests.
* *Static File Management:* Serves CSS stylesheets to style the application interface.

## Technologies Used
* *Python 3:* The core programming language.
* *Flask:* A lightweight WSGI web application framework.
* *HTML5:* For structuring the web pages.
* *CSS3:* For styling the user interface.
* *Jinja2:* For templating logic within HTML.

## Installation and Execution

Follow the steps below to set up and run the project locally.

### 1. Prerequisites
Ensure that Python is installed on your system. You can verify this by running the following command in your terminal:
python --version

### 2. Install Dependencies
The project requires the Flask library. Install it using pip:
pip install flask

### 3. Run the Application
Navigate to the project directory in your terminal and execute the main application script:
python app.py

Once the server is running, open your web browser and navigate to the following URL:
http://127.0.0.1:5000/

## Project Structure

The project adheres to the standard Flask directory structure:

* *app.py:* The main entry point of the application containing route definitions and logic.
* *templates/:* Directory containing HTML files (e.g., index.html).
* *static/:* Directory containing static assets such as CSS files (e.g., style.css).

