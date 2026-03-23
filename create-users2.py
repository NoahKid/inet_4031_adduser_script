#!/usr/bin/python3

# INET4031
# Noah Kidanemariam
# Date Created: March 22, 2026
# Date Last Modified: March 22, 2026

# os is used to run Linux system commands
# re is used to detect comment lines in the input file
import os
import re

# This script supports two modes:
# Dry-run mode (Y): the script prints the commands that would run without making changes to the system.
# Real mode (N): the script actually runs the commands to create users, set passwords, and assign groups.
# This makes it safer to test the script before applying real changes.

def main():
    # Prompt the user to choose between dry-run mode and real execution
    mode = input("Run in dry-run mode? (Y/N): ").strip().upper()

    # Open the input file and process it one line at a time
    with open("create-users.input", "r") as file:
        for line in file:

            # Check whether the line begins with #, which means it is a comment line
            match = re.match("^#", line)

            # Split the line into fields using : as the delimiter
            fields = line.strip().split(':')

            # Skip comment lines and lines that do not contain the correct number of fields
            if match or len(fields) != 5:
                if mode == 'Y':
                    print("Skipping invalid or comment line:", line.strip())
                continue

            # Store the username, password, and GECOS information from the input file
            username = fields[0]
            password = fields[1]
            gecos = "%s %s,,," % (fields[3], fields[2])

            # Split the group field by commas so multiple groups can be processed
            groups = fields[4].split(',')

            # Build the command used to create the user account
            print("==> Creating account for %s..." % (username))
            cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos, username)

            # If dry-run is selected, print the command instead of executing it
            # If real mode is selected, execute the command on the system
            if mode == 'Y':
                print(cmd)
            else:
                os.system(cmd)

            # Build the command used to set the user's password
            print("==> Setting the password for %s..." % (username))
            cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password, password, username)

            # If dry-run is selected, print the command instead of executing it
            # If real mode is selected, execute the command on the system
            if mode == 'Y':
                print(cmd)
            else:
                os.system(cmd)

            # Process each group in the group list
            for group in groups:
                # If the group is not -, add the user to that group
                if group != '-':
                    print("==> Assigning %s to the %s group..." % (username, group))
                    cmd = "/usr/sbin/adduser %s %s" % (username, group)

                    # If dry-run is selected, print the command instead of executing it
                    # If real mode is selected, execute the command on the system
                    if mode == 'Y':
                        print(cmd)
                    else:
                        os.system(cmd)
                else:
                    # In dry-run mode, show that no group assignment is being made
                    if mode == 'Y':
                        print("Skipping group assignment for", username)

if __name__ == '__main__':
    main()
