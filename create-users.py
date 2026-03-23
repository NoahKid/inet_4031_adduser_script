#!/usr/bin/python3

# INET4031
# Noah Kidanemariam
# Date Created:3/22/26
# Date Last Modified:3/22/26

# os is used to run Linux system commands from Python
# re is used for regular expression matching
# sys is used to read input from standard input line by line
import os
import re
import sys

def main():
    for line in sys.stdin:

        # Check if the line starts with #, which means it is a comment line in the input file and should be skipped
        match = re.match("^#",line)

        # Remove extra whitespace and split the line into fields using : as the delimiter
        fields = line.strip().split(':')

        # Skip the line if it is a comment line or if it does not contain exactly 5 required fields
        if match or len(fields) != 5:
            continue

        # Store the username and password, then build the GECOS field that will be written to the passwd file
        username = fields[0]
        password = fields[1]
        gecos = "%s %s,,," % (fields[3],fields[2])

        # Split the group field by commas so the script can process multiple group assignments for one user
        groups = fields[4].split(',')

        # Display a status message so the admin knows which user account is being processed
        print("==> Creating account for %s..." % (username))

        # Build the adduser command with the disabled password option and the GECOS information
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos,username)

        # Print the command during a dry run instead of actually creating the account
        #print(cmd)

        # Run the command to create the user account on the system
        #os.system(cmd)

        # Display a status message showing that the script is now setting the user's password
        print("==> Setting the password for %s..." % (username))

        # Build the command that sends the password twice into passwd so the user's password is set automatically
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password,password,username)

        # Print the password command during a dry run instead of actually changing the password
        #print(cmd)

        # Run the command to apply the user's password on the system
        #os.system(cmd)

        for group in groups:
            # Only add the user to a group if the group value is not "-" because - means no group should be added
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username,group))
                cmd = "/usr/sbin/adduser %s %s" % (username,group)

                # Print the group assignment command during a dry run
                #print(cmd)

                # Run the command to add the user to the specified group
                #os.system(cmd)

if __name__ == '__main__':
    main()
