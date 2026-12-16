#Task 1
count = 0

with open("server_log.txt", "r", encoding="utf-8") as f_in:
    with open("errors_only.txt", "w", encoding="utf-8") as f_out:
        for line in f_in:
            if "ERROR" in line or "CRITICAL" in line:
                f_out.write(line)
                count += 1

print(f"Найдено {count} критических ошибок")

#Task 2
stats = {"INFO": 0, "WARNING": 0, "ERROR": 0, "CRITICAL": 0}

with open("server_log.txt", "r", encoding="utf-8") as f:
    for line in f:
        parts = line.split()
        if len(parts) >= 3:
            level = parts[2]
            if level in stats:
                stats[level] += 1

for level, count in stats.items():
    print(f"{level}: {count}")
    
#Task 3
participants = []

with open("olimp.txt", "r", encoding="utf-8") as f:
    for line in f:
        parts = line.strip().split()
        if len(parts) == 3:
            surname = parts[0]
            name = parts[1]
            score = int(parts[2])
            participants.append((surname, name, score))

participants.sort(key=lambda x: x[2], reverse=True)

winner = participants[0]
print(f"Победитель: {winner[0]} {winner[1]}, баллы: {winner[2]}")

prize = None
for p in participants:
    if p[2] != winner[2]:
        prize = p
        break

if prize is not None:
    print(f"Призёр: {prize[0]} {prize[1]}, баллы: {prize[2]}")


#Task 4
with open("secret.txt", "r", encoding="utf-8") as f_in:
    with open("secret_anonymized.txt", "w", encoding="utf-8") as f_out:
        for line in f_in:
            line = line.strip()
            if not line:
                continue

            parts = line.rsplit(", email: ", 1)
            if len(parts) != 2:
                continue

            left_part = parts[0]
            email = parts[1]

            phone_part = left_part.rsplit(", тел: ", 1)
            name = phone_part[0]
            phone = phone_part[1]

            masked_phone = "*" * (len(phone) - 2) + phone[-2:]

            email_parts = email.split("@")
            if len(email_parts) == 2:
                local = email_parts[0]
                domain = email_parts[1]
                masked_email = local[0] + "***@" + domain
            else:
                masked_email = email

            f_out.write(f"{name}, тел: {masked_phone}, email: {masked_email}\n")

#Task 5
import string

with open("article.txt", "r", encoding="utf-8") as f:
    text = f.read()

text = text.lower()

for ch in string.punctuation:
    text = text.replace(ch, " ")

words = text.split()

word_counts = {}
for word in words:
    word_counts[word] = word_counts.get(word, 0) + 1

sorted_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)

print("ТОП-5 самых частых слов:")
for word, count in sorted_words[:5]:
    print(f"{word}: {count}")



#Task 6
def t9_encode(text):
    keyboard = {
        'a': '2', 'b': '22', 'c': '222',
        'd': '3', 'e': '33', 'f': '333',
        'g': '4', 'h': '44', 'i': '444',
        'j': '5', 'k': '55', 'l': '555',
        'm': '6', 'n': '66', 'o': '666',
        'p': '7', 'q': '77', 'r': '777', 's': '7777',
        't': '8', 'u': '88', 'v': '888',
        'w': '9', 'x': '99', 'y': '999', 'z': '9999',
        ' ': '0'
    }

    result = ""
    for ch in text.lower():
        if ch in keyboard:
            result += keyboard[ch]
    return result

user_text = input("Введите текст: ")
print(t9_encode(user_text))

#Task 7
import json

with open("servers.json", "r", encoding="utf-8") as f:
    servers = json.load(f)

online = 0
offline = 0
maintenance = 0
offline_servers = []

for name, status in servers.items():
    if status == "online":
        online += 1
    elif status == "offline":
        offline += 1
        offline_servers.append(name)
    elif status == "maintenance":
        maintenance += 1

print(f"Online: {online}")
print(f"Offline: {offline}")
print(f"Maintenance: {maintenance}")
print(f"Упавшие серверы: {offline_servers}")

#Task 8
import json

with open("playlist.json", "r", encoding="utf-8") as f:
    playlist = json.load(f)

print("Доступные жанры:", list(playlist.keys()))

genre = input("Введите жанр: ")

if genre in playlist:
    print(f"Песни в жанре {genre}:")
    for song in playlist[genre]:
        print(song)
else:
    print("Такого жанра нет.")

new_song = input("Введите название нового трека: ")
new_genre = input("Введите жанр: ")

if new_genre not in playlist:
    playlist[new_genre] = []
playlist[new_genre].append(new_song)

with open("playlist.json", "w", encoding="utf-8") as f:
    json.dump(playlist, f, ensure_ascii=False, indent=4)

print("Плейлист обновлён.")

#Task 9
import json

with open("movies.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print("База данных:", data["database_name"])

movies = data["movies"]
print("Всего фильмов:", len(movies))

first = movies[0]
print(f"Первый фильм: {first['title']} ({first['year']})")

sorted_movies = sorted(movies, key=lambda m: m["rating"], reverse=True)

print("Топ-5 фильмов по рейтингу:")
for i, movie in enumerate(sorted_movies[:5], start=1):
    print(f"{i}. {movie['title']} ({movie['year']}) — Рейтинг: {movie['rating']}")