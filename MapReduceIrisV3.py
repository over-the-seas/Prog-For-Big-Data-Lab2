# Calculates the avg sepal width and petal length for the Iris-versicolor

from mrjob.job import MRJob
from mrjob.step import MRStep
import re

DATA_RE = re.compile(r"[\w.-]+")    # find seqs of letters, numbers, decimals and hyphenated words

class MRProb2_3(MRJob):

    def steps(self):      # define the functions for the mapper and the reducer
        return [
            MRStep(mapper=self.mapper,
                   reducer=self.reducer)
        ]

    def mapper(self, _, line):
        data = DATA_RE.findall(line)
        if len(data) == 5 and data[4] == "Iris-versicolor":  # if Iris-versicolor is in the line then process it
            sepal_width = float(data[1])                     # get the sepal width 
            petal_length = float(data[2])                    # get the sepal length 
            yield ("sepal width", sepal_width)               # return key and value
            yield ("petal length", petal_length)             # return key and value

    def reducer(self, key, values):
        size, total = 0, 0                                      # init the variables
        for val in values:                                      # loop thru the data
            size += 1                                           # increment count
            total += val                                        # accumulate values            
        yield (f"versicolor avg {key}", round(total,1) / size)  # return avg

if __name__ == '__main__':
    MRProb2_3.run()