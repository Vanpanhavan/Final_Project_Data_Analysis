import numpy as np
import matplotlib.pyplot as plt
import math

# sampling distribution for sample mean
def sampling_distribution_mean(data, col):
    # Step 1: Create a non-normal population
    np.random.seed(42)
    population = data[col]

    # Step 2: Parameters
    sample_sizes = [30, 50, 100, 200, 300]
    num_samples = 10000
    for sample_size in sample_sizes:
        sample_means = []
        # Step 3: Draw samples and compute means
        for _ in range(num_samples):
            sample = np.random.choice(population, sample_size, replace=True)
            sample_means.append(np.mean(sample))

        # Step 4: Plot sampling distribution
        plt.hist(sample_means, bins=30, edgecolor='black', density=True)
        plt.title("Sampling Distribution of Sample Means")
        plt.xlabel(f"Sample Mean(sample_size = {sample_size})")
        plt.ylabel("Frequency")
        plt.show()

        # Step 5: Calculate Standard Error
        reference_mean = np.mean(sample_means)
        print(f"Reference Mean of Sampling Distribution: {reference_mean:.4f}")
        stand_error = np.std(sample_means)
        print(f"Standard Error of Sampling Distribution: {stand_error:.4f}")
        std_dev = stand_error*(math.sqrt(sample_size))
        theo_std_dev = np.std(data[col])
        print(f"Standard Diviation of population: {std_dev:.4f}")
        print(f"Theorical Standard Diviation of population: {theo_std_dev:.4f}")

# Standard Error can change according to sample size, but standard diviation of population will not change

# Ex
# sampling_distribution_mean(data, "RestingBP")

# hypothesis testing
from scipy.stats import norm
from scipy.stats import t
def hypothesis_testing_for_mean(reference_mean, sample_mean, sample_size, significant_level, test_tailed, standard_deviation=None, sample_standard_deviation=None):
    t_score = None
    z_score = None
    if sample_size > 30 or standard_deviation is not None:
        try:
            if standard_deviation is None:
                z_score = (sample_mean - reference_mean)*(math.sqrt(sample_size))/sample_standard_deviation
            else:
                z_score = (sample_mean - reference_mean)*(math.sqrt(sample_size))/standard_deviation
        except Exception as e:
            print(f"Error: {e}")
    else:
        t_score = (sample_mean - reference_mean)*(math.sqrt(sample_size))/sample_standard_deviation
    if not t_score:
        if test_tailed.lower() == "left-tailed":
            p_value =  norm.cdf(z_score)
        elif test_tailed.lower() == "right-tailed":
            p_value =  1 - norm.cdf(z_score)
        elif test_tailed.lower() == "both-tailed":
            p_value =  2*(1 - norm.cdf(abs(z_score)))
        else:
            return "Wrong name for test tailed"

    else:
        if test_tailed.lower() == "left-tailed":
            p_value =  t.cdf(t_score, sample_size-1)
        elif test_tailed.lower() == "right-tailed":
            p_value =  1 - t.cdf(t_score, sample_size-1)
        elif test_tailed.lower() == "both-tailed":
            p_value =  2*(1 - t.cdf(abs(t_score), sample_size-1))
        else:
            return "Wrong name for test tailed"

    if p_value > significant_level:
        return False, p_value
    else:
        return True, p_value

# Ex
# Reject, p_value = hypothesis_testing_for_mean(reference_mean=132.4023, sample_mean=140, standard_deviation=18.6279, sample_size=30, significant_level=0.05, test_tailed="both-tailed")
# print(f"Reject: {Reject}\np_value: {p_value}")
        
# find pr
def normal_distribution_probability(observed_value, sign, reference_mean=None, sample_mean=None, standard_deviation=None, sample_standard_deviation=None, sample_size=None):
    t_score = None
    z_score = None
    if not reference_mean and not standard_deviation:
        if not sample_mean or not sample_standard_deviation or sample_size:
            raise Exception("Specify sample_mean, sample_standard_deviation and sample_size")
        t_score = (observed_value - sample_mean)/(sample_standard_deviation*math.sqrt(1 + 1/sample_size))
    elif not standard_deviation:
        if not sample_standard_deviation or sample_size:
            raise Exception("Specify sample_standard_deviation and sample_size")
        t_score = (observed_value - reference_mean)/(sample_standard_deviation*math.sqrt((sample_size - 1)/sample_size))
    elif not reference_mean:
        if not sample_mean or not sample_size:
            raise Exception("Specify sample_mean and sample_size")
        z_score = (observed_value - sample_mean)/(standard_deviation*math.sqrt(1 + 1/sample_size))
    else:
        z_score = (observed_value - reference_mean)/standard_deviation

    if not t_score:
        if sign.lower() == "<":
            p_value =  norm.cdf(z_score)
        elif sign.lower() == ">":
            p_value =  1 - norm.cdf(z_score)
        else:
            raise Exception("Specify correct sign")
    else:
        if sign.lower() == "<":
            p_value =  t.cdf(t_score, sample_size -1)
        elif sign.lower() == ">":
            p_value =  1 - t.cdf(t_score, sample_size -1)
        else:
            raise Exception("Specify correct sign")
    return p_value
    
# Ex
# normal_distribution_probability(160, ">", reference_mean=None, sample_mean=132.3636, standard_deviation=18.3636, sample_standard_deviation=None, sample_size=12)
# normal_distribution_probability(160, ">", reference_mean=132.3636, sample_mean=None, standard_deviation=18.3636, sample_standard_deviation=None, sample_size=None)
# p1 = normal_distribution_probability(160, "<", reference_mean=132.3636, sample_mean=None, standard_deviation=18.3636, sample_standard_deviation=None, sample_size=None)
# p2 = normal_distribution_probability(140, "<", reference_mean=132.3636, sample_mean=None, standard_deviation=18.3636, sample_standard_deviation=None, sample_size=None)
# p_value_between = abs(p1 - p2)