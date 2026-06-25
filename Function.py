def reverse_per_kata(kalimat):
    """
    Fungsi untuk membalik setiap kata
    tanpa mengubah urutan katanya.
    """

    kata = kalimat.split()
    hasil = []

    for k in kata:
        hasil.append(k[::-1])

    return " ".join(hasil)

# Function 2: Mengurutkan kata
def urutkan_kalimat(kalimat, urutan):
    """
    Fungsi untuk mengurutkan kata
    berdasarkan list urutan yang diberikan.
    """

    kata = kalimat.split()
    hasil = []

    for i in urutan:
        hasil.append(kata[i - 1])

    return " ".join(hasil)


# Function 3: Mengganti huruf vokal
def ganti_vokal(kalimat, opsi):
    """
    opsi = 1 -> ganti vokal kecil
    opsi = 2 -> ganti vokal kapital
    """

    hasil = ""

    for huruf in kalimat:

        if opsi == 1:
            if huruf == "a":
                hasil += "4"
            elif huruf == "i":
                hasil += "1"
            elif huruf == "u":
                hasil += "|_|"
            elif huruf == "e":
                hasil += "3"
            elif huruf == "o":
                hasil += "0"
            else:
                hasil += huruf

        elif opsi == 2:
            if huruf == "A":
                hasil += "4"
            elif huruf == "I":
                hasil += "1"
            elif huruf == "U":
                hasil += "|_|"
            elif huruf == "E":
                hasil += "3"
            elif huruf == "O":
                hasil += "0"
            else:
                hasil += huruf

    return hasil


# Pengujian Program

print(reverse_per_kata("AKU CINTA KAMU"))
print(urutkan_kalimat("HARI INI SEDANG BELAJAR PYTHON", [5, 1, 4, 3, 2]))
print(ganti_vokal("Aku Cinta Kamu", 1))
print(ganti_vokal("Aku Cinta Kamu", 2))