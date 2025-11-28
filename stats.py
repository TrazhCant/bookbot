def count_words(text):
        words = text.split()
        return len(words)

def count_chars(text):
	chars_dict = {}
	lowered = text.lower()

	for char in lowered:
		if char.isalpha():
			if char in chars_dict:
				chars_dict[char] += 1
			else:
				chars_dict[char] = 1
	return chars_dict

def chars_dict_to_sorted_list(char_dict):
	def sort_key(item):
		return item["num"]

	char_list = []
	for char, count in char_dict.items():
		if char.isalpha():
			char_list.append({"char": char, "num": count})

	char_list.sort(key=sort_key, reverse=True)
	return char_list
