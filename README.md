# Bingo Game Project

## Description
This is a Python-based Bingo game application that allows users to configure bingo games, purchase bingo cards, visualize purchases, and play the bingo game interactively.

## Features
- **Configuration**: Set up bingo game information including name, cost, date, and time
- **Purchase System**: Buy bingo cards with validation for customer information (name, DNI, email)
- **Purchase Visualization**: View all purchases with details including customer name, date/time, quantity, series numbers, and totals
- **Interactive Bingo Game**: Play the bingo game with random number generation and tracking
- **Results Saving**: Save game results to a text file

## How to Run
1. Make sure you have Python installed on your system
2. Run the program using: `python main.py`
3. Follow the menu options to configure, purchase, view, or play bingo

## Menu Options
1. **Configure Information**: Set the bingo name, cost, and other game details
2. **Buy Bingos**: Purchase bingo cards with customer information validation
3. **View Purchases**: See all purchases with customer details and bingo series
4. **Bingo Game**: Play the interactive bingo game with random number generation

## Game Mechanics
- Each bingo card is a 5x6 grid with the letters B-I-N-G-O at the top
- Numbers are distributed across columns: B(1-15), I(16-30), N(31-45), G(46-60), O(61-75)
- The center space is marked with a "*" (free space)
- During gameplay, random numbers are generated and players can see which of their bingos have the most marked numbers
- The game tracks the 5 bingos with the most marked numbers
- The first bingo to get all 24 numbers marked (excluding the free space) wins

## File Structure
- `main.py`: Main application file with the menu and control flow
- `funciones.py`: Contains all the functionality for the bingo system
- `resultados_bingo.txt`: File where game results are saved (created during gameplay)

## Validation
- Name: Only alphabetic characters and spaces allowed
- DNI: Must be 8 digits
- Email: Must contain @ and end with gmail.com, hotmail.com, or outlook.com
- Quantity: Must be a positive number
- Cost: Must be a positive number