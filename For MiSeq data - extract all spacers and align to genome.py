from Bio import SeqIO
import operator
import mmap
import gzip

def spacer_finder(deep_seq_file, name_output_file, genome_for, genome_revcomp, virus_for, virus_revcomp):
#   # handle1 = gzip.open(deep_seq_file, "r") if gzip files

    handle1 = gzip.open(deep_seq_file, "r")
    recs1 = SeqIO.parse(handle1, 'fastq')

    nophage_seq = open(name_output_file, 'w')

    # open the genome txt file needed to match the spacer at the end of this code
    forward = open(genome_for)
    reverse = open(genome_revcomp)
    forward2 = open(virus_for)
    reverse2 = open (virus_revcomp)

    spacers_nophage = {}
    reads = 0
    # extract spacers from determined indexes file
    for r in recs1:
        reads = reads + 1
        if reads % 100000 == 0:
            print (reads)

#P1 repeats
        #repeat1 = 'GTTTCAGACGAACCCTTGTGGGATTGAAGC'
        #repeat2 = 'GTTTCAGACGAACCCTT'

#P2 repeats
        repeat1 = 'GTTTCAGACGAACCCTTGTGGGTTTGAAGC'
        repeat2 = 'GTTTCAGACGAACCCTT'

        sequence = r.seq

        rep1 = sequence.find(repeat1)

        if (rep1 != -1):

            sequence = sequence[rep1 + 30:]
            rep2 = sequence.find(repeat2)

            if rep2 != -1:
                spacer = sequence[:rep2]

                if spacer in spacers_nophage:
                    spacers_nophage[spacer] += 1

                else:
                    spacers_nophage[spacer] = 1

        else:
            rev_comp_seq = sequence.reverse_complement()
            rep1 = rev_comp_seq.find(repeat1)

            if (rep1 != -1):
                rev_comp_seq = rev_comp_seq[rep1 + 30:]
                rep2 = rev_comp_seq.find(repeat2)

                if rep2 != -1:
                    spacer = rev_comp_seq[rep2 - 36:rep2]

                    if spacer in spacers_nophage:
                        spacers_nophage[spacer] += 1

                    else:
                        spacers_nophage[spacer] = 1



    spacers_nophage = sorted(spacers_nophage.items(), key=operator.itemgetter(1), reverse=True)

    # creates a file with spacer, reads, location
    spacer_count = 0
    for spacer in spacers_nophage:

        f = mmap.mmap(forward.fileno(), 0, access=mmap.ACCESS_READ)
        r = mmap.mmap(reverse.fileno(), 0, access=mmap.ACCESS_READ)
        f2 = mmap.mmap(forward2.fileno(), 0, access=mmap.ACCESS_READ)
        r2 = mmap.mmap(reverse2.fileno(), 0, access=mmap.ACCESS_READ)

        # search in the forward orientation
        location = f.find(str(spacer[0]))
        #find length of spacer
        length_of_spacer = len(spacer[0])
        if (location != -1):
            PAMup = f[location-10:location]
            PAMdown = f[location +length_of_spacer:location+length_of_spacer+10]
            nophage_seq.write(str(spacer[0]) + "\t" + str(spacer[1]) + "\t" + str(location) + "\t" + str(PAMup) +"\t" + str(PAMdown) + "\t" + "top_chromosome" + "\t" + "\n")

        else:
            # search in reverse orientation
            location = r.find(str(spacer[0]))
            if (location != -1):
                loc = (len(r) - location)
                PAMup = r[location -10:location]
                PAMdown = r[location +length_of_spacer:location+length_of_spacer+10]
                nophage_seq.write(
                    str(spacer[0]) + "\t" + str(spacer[1]) + "\t" + str(loc) + "\t" + str(PAMup) +"\t" + str(PAMdown) + "\t" + "bottom_chromosome" + "\t" + "\n")
            else:
                location = f2.find(str(spacer[0]))
                if (location != -1):
                    PAMup = f2[location - 10:location]
                    PAMdown = f2[location + length_of_spacer:location + length_of_spacer + 10]
                    nophage_seq.write(
                    str(spacer[0]) + "\t" + str(spacer[1]) + "\t" + str(location) + "\t" + str(PAMup) +"\t" + str(PAMdown) + "\t" + "top_virus" + "\t" + "\n")

                else:
                # search in reverse orientation
                    location = r2.find(str(spacer[0]))
                    if (location != -1):
                        loc = (len(r2) - location)
                        PAMup = r[location - 10:location]
                        PAMdown = r[location + length_of_spacer:location + length_of_spacer + 10]
                        nophage_seq.write(
                        str(spacer[0]) + "\t" + str(spacer[1]) + "\t" + str(loc) + "\t" + str(PAMup) +"\t" + str(PAMdown) + "\t" + "bottom_virus" + "\t" + "\n")

                    else:
                        nophage_seq.write(str(spacer[0]) + "\t" + str(spacer[1]) + "\t" + '0' +"\t" + '0' +"\t" + '0' + "\t" + "not found" + "\t" + "\n")

    nophage_seq.close()

spacer_finder('deep_seq_file','name_output_file', "hfx_whole_genome_for.txt", "hfx_whole_genome_rev_comp.txt", "HFPV1_for.txt", "HFPV1_rev_comp.txt")