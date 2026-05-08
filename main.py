meme_dict = {
            "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
            "LOL": "Tanggapan umum terhadap sesuatu yang lucu", 
            "NONCHALANT": "seseorang yang cuek atau santai", 
            "RIZZ": "mempunyai charisma yang tinggi"
            ""
            
            }
for i in range (5):
    word = input("Ketik kata yang tidak Kamu mengerti (gunakan huruf kapital semua!): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("kata ini tidak ditemukan di kamus")
    # Apa yang harus kita lakukan jika kata itu tidak ditemukan?
    
