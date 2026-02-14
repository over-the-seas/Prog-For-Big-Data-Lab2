# Calculates the avg sepal width for the Iris-versicolor

from mrjob.job import MRJob
from mrjob.step import MRStep
import re

DATA_RE = re.compile(r"[\w.-]+")   # find seqs of letters, numbers, decimals and hyphenated words

class MRProb2_3(MRJob):

    def steps(self):       # define the functions for the mapper and the reducer
        return [
            MRStep(mapper=self.mapper_get_sepW_versicolor,
                   reducer=self.reducer_get_avg)
        ]

    def mapper_get_sepW_versicolor(self, _, line):
        data = DATA_RE.findall(line)
        if "Iris-versicolor" in data:       # if Iris-versicolor is in the line then process it
            sep_W = float(data[1])          # get the sepal width 
            yield ("sepal width", sep_W)    # return key and value

    def reducer_get_avg(self, key, values):
        size, total = 0, 0                                           # init the variables
        for val in values:                                           # loop thru the data
            size += 1                                                # increment count
            total += val                                             # accumulate values
        yield ("versicolor sepal width avg", round(total,1) / size)  # return avg
        
if __name__ == '__main__':
    MRProb2_3.run()