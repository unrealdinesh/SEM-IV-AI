# Write a program to implement Naïve Bayes algorithm.

class NaiveBayesClassifier:
    def __init__(self):
        self.class_priors = {}
        self.conditional_probs = {}
        self.classes = []

    def fit(self, X, y):
        """
        Trains the Naive Bayes classifier on categorical features X and labels y.
        """
        num_samples = len(y)
        num_features = len(X[0])
        self.classes = list(set(y))

        # 1. Calculate Class Priors: P(c)
        for c in self.classes:
            self.class_priors[c] = y.count(c) / num_samples

        # 2. Calculate Conditional Probabilities: P(x_i | c) with Laplace smoothing
        self.conditional_probs = {c: [{} for _ in range(num_features)] for c in self.classes}

        for feature_idx in range(num_features):
            # All unique values for this feature across the dataset
            all_feature_values = list(set(sample[feature_idx] for sample in X))
            num_unique_values = len(all_feature_values)

            for c in self.classes:
                # Samples belonging to class c
                samples_in_class = [X[i] for i in range(num_samples) if y[i] == c]
                total_in_class = len(samples_in_class)

                for val in all_feature_values:
                    # Count occurrences of val for feature_idx in class c
                    count = sum(1 for sample in samples_in_class if sample[feature_idx] == val)
                    # Laplace smoothing: (count + 1) / (total_in_class + num_unique_values)
                    prob = (count + 1) / (total_in_class + num_unique_values)
                    self.conditional_probs[c][feature_idx][val] = prob

    def predict(self, sample):
        """
        Predicts the class label for a single feature vector.
        """
        posteriors = {}

        for c in self.classes:
            # Start with prior probability: P(c)
            prob = self.class_priors[c]

            # Multiply by likelihoods: P(x_i | c)
            for feature_idx, val in enumerate(sample):
                feature_probs = self.conditional_probs[c][feature_idx]
                # If unseen value during testing, fallback to 1 / (len + 1)
                prob *= feature_probs.get(val, 1 / (len(feature_probs) + 1))

            posteriors[c] = prob

        # Return class with highest posterior probability
        return max(posteriors, key=posteriors.get), posteriors


# --- Demonstration with Classic 'Play Tennis' Dataset ---
if __name__ == "__main__":
    # Features: [Outlook, Temperature, Humidity, Wind]
    X_train = [
        ["Sunny", "Hot", "High", "Weak"],
        ["Sunny", "Hot", "High", "Strong"],
        ["Overcast", "Hot", "High", "Weak"],
        ["Rain", "Mild", "High", "Weak"],
        ["Rain", "Cool", "Normal", "Weak"],
        ["Rain", "Cool", "Normal", "Strong"],
        ["Overcast", "Cool", "Normal", "Strong"],
        ["Sunny", "Mild", "High", "Weak"],
        ["Sunny", "Cool", "Normal", "Weak"],
        ["Rain", "Mild", "Normal", "Weak"],
        ["Sunny", "Mild", "Normal", "Strong"],
        ["Overcast", "Mild", "High", "Strong"],
        ["Overcast", "Hot", "Normal", "Weak"],
        ["Rain", "Mild", "High", "Strong"]
    ]

    # Target: Play Tennis? (Yes / No)
    y_train = [
        "No", "No", "Yes", "Yes", "Yes", "No", "Yes",
        "No", "Yes", "Yes", "Yes", "Yes", "Yes", "No"
    ]

    nb = NaiveBayesClassifier()
    nb.fit(X_train, y_train)

    print("=== Naïve Bayes Classification (Play Tennis) ===")
    test_sample = ["Sunny", "Cool", "High", "Strong"]
    prediction, posteriors = nb.predict(test_sample)

    print(f"Test Query: Outlook={test_sample[0]}, Temp={test_sample[1]}, Humidity={test_sample[2]}, Wind={test_sample[3]}")
    print("\nPosterior Probabilities:")
    for c, prob in posteriors.items():
        print(f"  P({c}|X) ∝ {prob:.6f}")
    print(f"\nFinal Prediction: Play = {prediction}")
