import numpy 

def all_scores(movies, tastes):
    movies = numpy.asarray(movies)
    tastes = numpy.asarray(tastes)
    return movies @ tastes