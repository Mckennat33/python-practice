def format_name(full_name):
    new_name = full_name.lower().title().strip()
    print(new_name)
    initials = ''.join(word[0] for work in new_name.split()).upper()




format_name('  tHOMAS jOHN smith')