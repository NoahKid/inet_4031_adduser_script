# inet_4031_adduser_script

## Program Description
This Python script is able to automate the creation of Linux user accounts and group assignments using a structured input file.

## Program Operation
The script reads each line from create-users.input, processes the user data, and creates users and groups based on the values in the file.

## How to Run

Dry run:
./create-users.py < create-users.input

Real run:
sudo ./create-users.py < create-users.input
