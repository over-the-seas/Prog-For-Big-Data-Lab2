# Calculates the avg kernel length for the Class 1, 2 and 3 of the kernels

from mrjob.job import MRJob
from mrjob.step import MRStep
import re

DATA_RE = re.compile(r"[\w.-]+") # find seqs of letters, numbers, decimals and hyphenated words

class MRProb2_3(MRJob):

    def steps(self):    # define the functions for the mapper and the reducer
        return [
            MRStep(mapper=self.mapper_get_kernel_length_class,
                   reducer=self.reducer_get_avg)
        ]

    def mapper_get_kernel_length_class(self, _, line):
        data = DATA_RE.findall(line)
        if len(data) == 8:                      # if data exists
            classNo = data[7]                   # Get the kernel class example 1, 2 or 3
            kernel_length = float(data[3])      # Get the kernel length
            yield (classNo, kernel_length)      # return key and value

    def reducer_get_avg(self, classNo, values):
        size, total = 0, 0                                                    # init the variables
        for val in values:                                                    # loop thru the data
            size += 1                                                         # increment count
            total += val                                                      # accumulate values
        yield (f"Class {classNo} kernel length avg", round(total / size, 2))  # return avg
        
if __name__ == '__main__':
    MRProb2_3.run()
