



def convert(text):
    words = text.split()
    return len(words)





def char_count(text):
    lower = text.lower()
    alpha = {}
    for char in lower:
        if char in alpha:
            alpha[char] += 1
        else:
            alpha[char] = 1
    return alpha



def sort_on(dict):
    return dict["num"] 


def end_report(alpha):
    report =[]
    for char in alpha:
        if char.isalpha():
          mini = {"char": char, "num": alpha[char]}
          report.append(mini)

    report.sort(reverse=True, key=sort_on)
    return report