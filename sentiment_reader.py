def analyse_headlines():
	with open('headlines.txt', 'r') as sentiments:
		senti_obj = sentiments.readlines()

		bullish_words = ['hike', 'bullish', 'strong', 'beat', 'strengthens', 'rises']
		bearish_words = ['cut', 'bearish', 'weak', 'miss', 'weakens', 'lowers']
		neutral_words = ['holds', 'neutral', 'in line', 'stagnates']

		for sentiment in senti_obj:
			clean = sentiment.strip()
			if any(word in sentiment.lower() for word in bullish_words):
				label = 'Bullish'
			elif any(word in sentiment.lower() for word in bearish_words):
				label = 'Bearish'
			else:
				label = 'Neutral'
			print(f'{clean}: {label}')

analyse_headlines()
