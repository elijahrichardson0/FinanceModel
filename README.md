# Financial Operating System

## Brief Description
The Financial Operating System is a Python-based application that is being developed to record, organize, and analyze personal financial activity. The long-term goal is to create a complete financial management platform capable of tracking transactions, monitoring investment portfolios, forecasting future performance, and generating data-driven investment recommendations based on user-defined financial goals.

Rather than storing only current balances or portfolio values, the system is designed around an event-based architecture. Every financial event is permanently recorded, allowing the software to reconstruct account balances, portfolio holdings, and historical performance from a complete transaction history.

This project also serves as a learning project and portfolio piece, with an emphasis on software engineering, data analysis, quantitative finance, and clean program design.

## Design Philosophy
The project follows several core design principles:

- Record every financial event rather than only storing current balances.
Build the software using small, reusable, single-purpose functions.
- Separate user interaction, business logic, and data storage whenever possible.
- Design the system so that new financial event types can be added with minimal changes to existing code.
- Build a strong software foundation before implementing advanced quantitative analysis.

This architecture will make it possible to add increasingly sophisticated analytical tools without needing to redesign the application.

### Current Features
The current version establishes the foundation of the application.

Users can navigate through menus, select financial events, enter transaction information, validate their inputs, and generate transaction summaries. Development is currently focused on creating a flexible and expandable architecture before introducing permanent data storage and analytical functionality.

## Current Progress
- Interactive command-line menu system
- Event-based transaction selection
- Deposit and withdrawal transaction workflows
- User input validation
- Date validation
- Dollar amount validation
- Account validation
- Transaction summaries
- Modular function organization
## Project Structure
The program is organized into logical sections to keep responsibilities separated.

- Imports
- Menu Options
- Main Program
- Menu Display Functions
- User Input Functions
- Main Menu Handling Functions
- Record Event Functions
- Event Functions
- Data Collection Functions

Each function is designed to perform one specific task, making the program easier to understand, maintain, and expand.

## How to Run
1. Clone the repository.
2. Open a terminal in the project directory.
3. Run the program using:
python main.py

## Future Plans
The long-term roadmap includes:

- Permanent transaction database
- Support for multiple accounts
- Stock purchase and sale tracking
- Dividend tracking
- Interest tracking
- Cash flow analysis
- Portfolio valuation
- Automatic portfolio reconstruction from transaction history
- Live market data integration
- Historical performance tracking
- Investment allocation analysis
- Retirement planning tools
- Portfolio optimization
- Mathematical forecasting models
- Investment recommendation engine
- Monte Carlo simulations
- Risk and performance metrics
- Graphs and data visualizations
- Desktop graphical interface

## Learning Goals
This project is intended to strengthen my understanding of:

 - Python programming
 - Software architecture
 - Modular program design
 - Input validation
 - Data structures
 - Database design
 - Financial data modeling
 - Quantitative finance
 - Data analysis
 - Market data APIs
 - Version control with Git and GitHub

The objective is to build the project with a strong understanding of every component rather than relying on pre-written solutions.

## Technologies
Current technologies:

 - Python
 - Git
 - GitHub
 - Visual Studio Code

Planned technologies:

 - SQLite
 - Yahoo Finance API
 - Pandas
 - NumPy
 - Matplotlib
 - Tkinter or another desktop GUI framework

## Author
Elijah Richardson

Astrophysics Student

This project is being developed as a personal learning experience and as a portfolio project demonstrating software engineering, quantitative finance, and data analysis skills.