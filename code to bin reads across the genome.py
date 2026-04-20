#the results of "For MiSeq data - extract all spacers and align to genome.py" were imported to excel,
#spacers were filtered for appropriate size and to remove existing spacers from endogenous CRISPR arrays
#these results were then saved as a csv file and used as the input for this script

inputfile = "input csv of spacers"
output1 = "binned_10kb txt file"
output2 = "binned_1kb txt file"

inputfile2 = "input csv of spacers"
output3 = "binned_10kb_RPM txt file"
output4 = "binned_1kb_RPM txt file"
output5 = "binned_10bp_RPM txt file"


import csv
#parse through a cvs file of exce
#creates a dictionary to associate location and reads
dict_location_reads ={}
with open(inputfile,'rU') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        #if statement to add number of reads for the location if it's already in the dictionary
        if int(row['location']) in dict_location_reads:
            #I used print yaaaas to visualize that script is progressing correctly
            print ("yaaaas")
            dict_location_reads [int(row['location'])] += float(row['reads'])
        else:
            dict_location_reads [int(row['location'])] = float(row['reads'])


#create an empty dictionary with each bin 0 to 40 equal to 0
#401 if 10000 bp bins, 4007 if 1000 bp bins
bin_reads={}
bin_key= 0
bin_reads[bin_key] = 0
while bin_key != 401 :
    bin_key = int(bin_key +1)
    bin_reads[bin_key] = 0


print
# this go through the dictionary dict_location_reads and assign the number of reads for each bin location into the empyt bin dictionary just created
for key, value in dict_location_reads.iteritems():
    bin_location=int(key/10000)
    bin_reads[bin_location] += value

#create a txt file with the first column being the bin location 0=0to502bp, 1=503to1005bp... and the second column the number of spacer reads for bin location
txtfile = open (output1, 'w')

for key, value in bin_reads.iteritems():
    txtfile.write( str(key)+"\t" + str(value) +"\n")

txtfile.close()



import csv
#parse through a cvs file of exce
#creates a dictionary to associate location and reads
dict_location_reads ={}
with open(inputfile,'rU') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        #if statement to add number of reads for the location if it's already in the dictionary
        if int(row['location']) in dict_location_reads:
            print ("yaaaas")
            dict_location_reads [int(row['location'])] += float(row['reads'])
        else:
            dict_location_reads [int(row['location'])] = float(row['reads'])


#create an empty dictionary with each bin 0 to 40 equal to 0
#401 if 10000 bp bins, 4007 if 1000 bp bins
bin_reads={}
bin_key= 0
bin_reads[bin_key] = 0
while bin_key != 4007 :
    bin_key = int(bin_key +1)
    bin_reads[bin_key] = 0


print
# this go through the dictionary dict_location_reads and assign the number of reads for each bin location into the empyt bin dictionary just created
for key, value in dict_location_reads.iteritems():
    bin_location=int(key/1000)
    bin_reads[bin_location] += value

#create a txt file with the first column being the bin location 0=0to502bp, 1=503to1005bp... and the second column the number of spacer reads for bin location
txtfile = open (output2, 'w')

for key, value in bin_reads.iteritems():
    txtfile.write( str(key)+"\t" + str(value) +"\n")

txtfile.close()


import csv
#parse through a cvs file of exce
#creates a dictionary to associate location and reads
dict_location_reads ={}
with open(inputfile2,'rU') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        #if statement to add number of reads for the location if it's already in the dictionary
        if int(row['location']) in dict_location_reads:
            print ("yaaaas")
            dict_location_reads [int(row['location'])] += float(row['RPMspc'])
        else:
            dict_location_reads [int(row['location'])] = float(row['RPMspc'])


#create an empty dictionary with each bin 0 to 40 equal to 0
#401 if 10000 bp bins, 4007 if 1000 bp bins
bin_reads={}
bin_key= 0
bin_reads[bin_key] = 0
while bin_key != 401 :
    bin_key = int(bin_key +1)
    bin_reads[bin_key] = 0


print
# this go through the dictionary dict_location_reads and assign the number of reads for each bin location into the empyt bin dictionary just created
for key, value in dict_location_reads.iteritems():
    bin_location=int(key/10000)
    bin_reads[bin_location] += value

#create a txt file with the first column being the bin location 0=0to502bp, 1=503to1005bp... and the second column the number of spacer reads for bin location
txtfile = open (output3, 'w')

for key, value in bin_reads.iteritems():
    txtfile.write( str(key)+"\t" + str(value) +"\n")

txtfile.close()



import csv
#parse through a cvs file of exce
#creates a dictionary to associate location and reads
dict_location_reads ={}
with open(inputfile2,'rU') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        #if statement to add number of reads for the location if it's already in the dictionary
        if int(row['location']) in dict_location_reads:
            print ("yaaaas")
            dict_location_reads [int(row['location'])] += float(row['RPMspc'])
        else:
            dict_location_reads [int(row['location'])] = float(row['RPMspc'])


#create an empty dictionary with each bin 0 to 40 equal to 0
#401 if 10000 bp bins, 4007 if 1000 bp bins
bin_reads={}
bin_key= 0
bin_reads[bin_key] = 0
while bin_key != 4007 :
    bin_key = int(bin_key +1)
    bin_reads[bin_key] = 0


print
# this go through the dictionary dict_location_reads and assign the number of reads for each bin location into the empyt bin dictionary just created
for key, value in dict_location_reads.iteritems():
    bin_location=int(key/1000)
    bin_reads[bin_location] += value

#create a txt file with the first column being the bin location 0=0to502bp, 1=503to1005bp... and the second column the number of spacer reads for bin location
txtfile = open (output4, 'w')

for key, value in bin_reads.iteritems():
    txtfile.write( str(key)+"\t" + str(value) +"\n")

txtfile.close()

import csv
#parse through a cvs file of exce
#creates a dictionary to associate location and reads
dict_location_reads ={}
with open(inputfile2,'rU') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        #if statement to add number of reads for the location if it's already in the dictionary
        if int(row['location']) in dict_location_reads:
            print ("yaaaas")
            dict_location_reads [int(row['location'])] += float(row['RPMspc'])
        else:
            dict_location_reads [int(row['location'])] = float(row['RPMspc'])


#create an empty dictionary with each bin 0 to 40 equal to 0
#401 if 10000 bp bins, 4007 if 1000 bp bins
bin_reads={}
bin_key= 0
bin_reads[bin_key] = 0
while bin_key != 400658 :
    bin_key = int(bin_key +1)
    bin_reads[bin_key] = 0


print
# this go through the dictionary dict_location_reads and assign the number of reads for each bin location into the empyt bin dictionary just created
for key, value in dict_location_reads.iteritems():
    bin_location=int(key/10)
    bin_reads[bin_location] += value

#create a txt file with the first column being the bin location 0=0to502bp, 1=503to1005bp... and the second column the number of spacer reads for bin location
txtfile = open (output5, 'w')

for key, value in bin_reads.iteritems():
    txtfile.write( str(key)+"\t" + str(value) +"\n")

txtfile.close()


