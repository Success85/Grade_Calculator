#!/bin/bash

#Folder where archived CSV files will be stored
archive_folder="archive"
log_file="organizer.log"

#Create the archive folder if it doesn't exist
if [ ! -d "$archive_folder" ]; then
    mkdir "$archive_folder"
    echo "$(date '+%Y-%m-%d %H:%M:%S') - Archive folder created." >> "$log_file"c
fi

#Loop through all CSV files in the current directory
for csv_file in *.csv; do

    #Skip if there are no CSV files
    [ -e "$csv_file" ] || continue

    #Create a timestamp for the archived file
    timestamp=$(date '+%Y%m%d-%H%M%S')

    #Create a new name for the archived CSV file
    new_file_name="${csv_file%.csv}-$timestamp.csv"

    #Log the archiving process
    echo "$(date '+%Y-%m-%d %H:%M:%S') - Archiving $file as $new_file_name" >> "$log_file"
    echo "Contents of $csv_file:" >> "$log_file"
    cat "$csv_file" >> "$log_file"
    echo "------------------------" >> "$log_file"

    #Move and rename the CSV file into the archive folder
    mv "$csv_file" "$archive_folder/$new_file_name"
done

#Print a completion message
echo "All CSV files have been archived successfully!"


