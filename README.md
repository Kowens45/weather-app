# Weather App (Dockerized)

## Description
This is a simple Python command-line application that retrieves weather information for a user-input city using an online weather service.

## Technologies Used
- Python 3
- requests library
- Docker

## How to Build the Docker Image
Open a terminal in this folder and run:
docker build -t weather-app .

## How to Run the Container
docker run -it weather-app

## Example Usage
Enter a city when prompted:
Enter a city: Kearney

## Expected Output
Displays current weather information for the entered city.

## Notes
No local installation of Python or dependencies is required when using Docker.
