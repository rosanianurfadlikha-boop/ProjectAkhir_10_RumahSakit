print('== RESEPSIONIS RUMAH SAKIT ==')

antrian = [
    {'nama': 'siti', 'umur': 22, 'keluhan': 'melahirkan', 'poli': 'poli kandungan', 'pembayaran': 'BPJS', 'biaya': 0, 'kamar': 'Regular', 'status': 'rawat inap', 'petugas': 'Sila (Shift Pagi)', 'dokter': '-', 'status_bayar': 'Ditanggung BPJS - Gratis'},
    {'nama': 'budi', 'umur': 45, 'keluhan': 'asma', 'poli': 'IGD', 'pembayaran': 'BPJS', 'biaya': 0, 'kamar': 'Regular', 'status': 'rawat inap', 'petugas': 'Pina (Shift Siang)', 'dokter': '-', 'status_bayar': 'Ditanggung BPJS - Gratis'},
    {'nama': 'preki', 'umur': 34, 'keluhan': 'jiwa', 'poli': 'poli psikiater', 'pembayaran': 'Umum/Pribadi', 'biaya': 0, 'kamar': 'VIP', 'status': 'rawat inap', 'petugas': 'Ela (Shift Malam)', 'dokter': '-', 'status_bayar': 'Belum Lunas - Tagihan Berjalan'},
]

shift_petugas={'pagi':['Sila'],
               'siang':['Pina'],
               'malam':['Ela']}

darurat = {'kecelakaan', 'alergi', 'keracunan', 'pendarahan', 'asma'}


dokter_per_poli = {
    'IGD': 'satria',
    'poli kandungan': 'rina',
    'poli gigi': 'riski',
    'poli psikiater': 'andi',
    'poli mata': 'dewi',
    'poli umum': 'satria'
}

users = {
    'admin': {'password': 'admin123', 'role': 'admin'},
    'sari': {'password': 'sari123', 'role': 'resepsionis'},
    'dede': {'password': 'dede123', 'role': 'resepsionis'},
    'satria': {'password': 'satria123', 'role': 'dokter', 'poli': 'IGD'},
    'rina': {'password': 'rina123', 'role': 'dokter', 'poli': 'poli kandungan'},
    'riski': {'password': 'riski123', 'role': 'dokter', 'poli': 'poli gigi'},
    'andi': {'password': 'andi123', 'role': 'dokter', 'poli': 'poli psikiater'},
    'dewi': {'password': 'dewi123', 'role': 'dokter', 'poli': 'poli mata'},
}

def login():
    print('== LOGIN DULU YA ==')
    while True:
        username = input('Username: ').lower()
        password = input('Password: ')
        if username in users and users[username]['password'] == password:
            role = users[username]['role']
            print(f'Login berhasil! Halo {username}, kamu adalah {role.upper()}')
            return role, username
        else:
            print('Username / password salah! Coba lagi.')

def tentukan_poli(keluhan, nama):
    if keluhan in darurat:
        poli = 'IGD'
        print(nama, 'DARURAT! LANGSUNG KE IGD!!!')
    elif keluhan == 'sakit gigi':
        poli = 'poli gigi'
    elif keluhan in ['melahirkan', 'kontraksi']:
        poli = 'poli kandungan'
    elif keluhan == 'sakit jiwa':
        poli = 'poli psikiater'
    elif keluhan == 'sakit mata':
        poli = 'poli mata'
    else:
        poli = 'poli umum'
    return poli

def tampilkan_antrian():
    print('\n== DAFTAR DATA PASIEN ==')
    if len(antrian) == 0:
        print('Antrian kosong!')
        return
    print("No".ljust(4) + "| Nama".ljust(10) + "| Umur".ljust(6) + "| Keluhan".ljust(22) + "| Poli".ljust(16) + "| Status".ljust(12) + "| Bayar".ljust(14) + "| Tagihan".ljust(12) + "| Kamar".ljust(10) + "| Petugas".ljust(20) + "| Dokter")
    print("-" * 140)
    nomor = 1
    for data in antrian:
        print(str(nomor).ljust(4) + "| " + str(data['nama']).ljust(10) + "| " + str(data['umur']).ljust(6) + "| " + str(data['keluhan']).ljust(22) + "| " + str(data['poli']).ljust(16) + "| " + str(data.get('status', 'rawat inap')).ljust(12) + "| " + str(data.get('pembayaran')).ljust(14) + "| " + str("Rp " + str(data.get('biaya'))).ljust(12) + "| " + str(data.get('kamar')).ljust(10) + "| " + str(data.get('petugas','-')).ljust(20) + "| " + str(data.get('dokter','-')))
        nomor = nomor + 1
    print("-" * 140)
    print("Detail Status Bayar:")
    print("Nama".ljust(10) + "| Status".ljust(12) + "| Status Bayar".ljust(30) + "| Tagihan".ljust(14) + "| Dokter")
    print("-" * 80)
    for data in antrian:
        print(str(data['nama']).ljust(10) + "| " + str(data.get('status','-')).ljust(12) + "| " + str(data.get('status_bayar','-')).ljust(30) + "| Rp " + str(data.get('biaya')).ljust(12) + "| " + str(data.get('dokter','-')))

def tambah_pasien():
    print('\n== TAMBAH PASIEN BARU ==')
    while True:
        nama = input('Masukkan nama pasien: ')
        if nama == '':
            print('Nama tidak boleh kosong! Isi ulang')
        else:
            try:
                int(nama)
                print('Nama tidak boleh angka! Isi pakai huruf ya!')
            except ValueError:
                break
    while True:
        try:
            umur = int(input('Umur pasien: '))
            if umur <= 0:
                print('Umur harus lebih dari 0')
            else:
                break
        except ValueError:
            print('Umur harus angka! Jangan huruf')
    while True:
        keluhan = input('Keluhan pasien: ').lower()
        if keluhan == '':
            print('Keluhan tidak boleh kosong')
        else:
            break
    pasien = {'nama': nama, 'umur': umur, 'keluhan': keluhan}
    poli = tentukan_poli(keluhan, nama)
    pasien['poli'] = poli
    pasien['status'] = 'rawat inap'
    pasien['dokter'] = '-'
    print('== HASIL PENENTUAN POLI ==')
    print("Nama".ljust(12) + "| Keluhan".ljust(15) + "| Poli")
    print("-" * 45)
    print(str(nama).ljust(12) + "| " + str(keluhan).ljust(15) + "| " + str(poli))
    if keluhan == 'kecelakaan':
        print('== PENGECEKAN KONDISI PASIEN ==')
        print("Pilihan".ljust(10) + "| Kondisi")
        print("-" * 28)
        print("1".ljust(10) + "| Masih hidup")
        print("2".ljust(10) + "| Meninggal")
        print("-" * 28)
        while True:
            kondisi = input('Pilih kondisi pasien (1/2): ')
            if kondisi == '1':
                pasien['keluhan'] = 'kecelakaan - masih hidup'
                pasien['poli'] = 'poli umum'
                pasien['status'] = 'Rawat Inap'
                print('Pasien masih hidup')
                break
            elif kondisi == '2':
                pasien['keluhan'] = 'kecelakaan - meninggal'
                pasien['poli'] = 'IGD'
                pasien['status'] = 'Pulang'
                print('Status meninggal berdasarkan pemeriksaan medis')
                break
            else:
                print('Pilihan tidak tersedia!')
    print('== PENENTUAN KAMAR & STATUS PEMBAYARAN ==')
    print("Pilihan".ljust(10) + "| Metode Pembayaran")
    print("-" * 32)
    print("1".ljust(10) + "| BPJS")
    print("2".ljust(10) + "| Umum / Pribadi")
    print("-" * 32)
    while True:
        pembayaran = input('Pilih metode pembayaran (1/2): ')
        if pembayaran == '1':
            metode = 'BPJS'
            kamar = 'Regular'
            biaya = 0
            status_bayar = 'Ditanggung BPJS - Gratis'
            break
        elif pembayaran == '2':
            metode = 'Umum/Pribadi'
            kamar = 'VIP'
            biaya = 0
            status_bayar = 'Belum Lunas - Tagihan Berjalan'
            break
        else:
            print('Pilihan tidak tersedia!')
    print('\n== HASIL PENENTUAN KAMAR ==')
    print("Nama".ljust(12) + "| Metode".ljust(14) + "| Kamar".ljust(10) + "| Status Bayar")
    print("-" * 70)
    print(str(nama).ljust(12) + "| " + str(metode).ljust(14) + "| " + str(kamar).ljust(10) + "| " + str(status_bayar))
    print("-" * 70)
    if metode == 'Umum/Pribadi':
        print('Catatan: Tagihan dibayar saat pasien boleh pulang')
    pasien['pembayaran'] = metode
    pasien['biaya'] = biaya
    pasien['kamar'] = kamar
    pasien['status_bayar'] = status_bayar
    pasien['petugas'] = petugas_yang_jaga()
    print('\n== PETUGAS YANG MELAYANI ==')
    print("Nama Pasien".ljust(12) + "| Dilayani Oleh")
    print("-" * 45)
    print(str(nama).ljust(12) + "| " + str(pasien['petugas']))
    antrian.append(pasien)
    print('== PASIEN MASUK ANTRIAN ==')
    print("Nama".ljust(12) + "| Nomor Antrian")
    print("-" * 30)
    print(str(nama).ljust(12) + "| " + str(len(antrian)))

def update_pasien():
    print('== UPDATE DATA PASIEN ==')
    if len(antrian) == 0:
        print('Antrian kosong!')
        return
    tampilkan_antrian()
    while True:
        try:
            nomor = int(input('Masukkan nomor pasien yang ingin diubah: '))
            if 1 <= nomor <= len(antrian):
                break
            else:
                print('Nomor pasien tidak tersedia! Coba lagi.')
        except ValueError:
            print('Nomor harus angka! Coba lagi.')
    pasien = antrian[nomor - 1]
    pasien['nama'] = input('Nama baru: ')
    while True:
        try:
            umur_baru = int(input('Umur baru: '))
            if umur_baru > 0:
                pasien['umur'] = umur_baru
                break
            else:
                print('Umur harus lebih dari 0!')
        except ValueError:
            print('Umur harus angka! Coba lagi.')
    pasien['keluhan'] = input('Keluhan baru: ').lower()
    pasien['poli'] = tentukan_poli(pasien['keluhan'], pasien['nama'])
    print('== HASIL UPDATE ==')
    print("Nama".ljust(12) + "| Umur".ljust(6) + "| Keluhan".ljust(15) + "| Poli")
    print("-" * 50)
    print(str(pasien['nama']).ljust(12) + "| " + str(pasien['umur']).ljust(6) + "| " + str(pasien['keluhan']).ljust(15) + "| " + str(pasien['poli']))
    print('Data pasien berhasil diperbarui!')

def hapus_pasien():
    print('\n== HAPUS DATA PASIEN ==')
    if len(antrian) == 0:
        print('Antrian kosong!')
        return
    tampilkan_antrian()
    while True:
        try:
            nomor = int(input('Masukkan nomor pasien yang ingin dihapus: '))
            if 1 <= nomor <= len(antrian):
                break
            else:
                print('Nomor pasien tidak tersedia! Coba lagi.')
        except ValueError:
            print('Nomor harus angka! Coba lagi.')
    data = antrian.pop(nomor - 1)
    print('== HASIL HAPUS ==')
    print("Nama".ljust(12) + "| Status")
    print("-" * 30)
    print(str(data['nama']).ljust(12) + "| Dihapus")
    print('Data pasien', data['nama'], 'berhasil dihapus!')

def mulai_pemeriksaan(user_login, role_login):
    print('\n== MULAI PEMERIKSAAN ==')
    if len(antrian) == 0:
        print('Tidak ada pasien di antrian!')
        return
    tampilkan_antrian()
    nama_cari = input('Masukkan nama pasien yang ingin diperiksa: ').strip().lower()
    dipanggil = None
    for pasien in antrian:
        if pasien['nama'].lower() == nama_cari:
            dipanggil = pasien
            break
    if dipanggil is None:
        print('Pasien tidak ditemukan dalam antrian!')
        return
   
    nama_dokter = dokter_per_poli.get(dipanggil['poli'], 'satria')
    print(f'\nMemanggil Dokter {nama_dokter} untuk memeriksa pasien {dipanggil["nama"]} ({dipanggil["poli"]})...')
    print(f'Dokter {nama_dokter} sedang memeriksa pasien {dipanggil["nama"]}...')
    print('Pemeriksaan sedang berjalan...')
    dipanggil['dokter'] = nama_dokter
    print('\n== DATA PASIEN DIPANGGIL ==')
    print("Nama".ljust(12) + "| Umur".ljust(6) + "| Keluhan".ljust(22) + "| Poli".ljust(16) + "| Status".ljust(12) + "| Bayar".ljust(14) + "| Kamar".ljust(10) + "| Petugas".ljust(20) + "| Dokter")
    print("-" * 140)
    print(str(dipanggil['nama']).ljust(12) + "| " + str(dipanggil['umur']).ljust(6) + "| " + str(dipanggil['keluhan']).ljust(22) + "| " + str(dipanggil['poli']).ljust(16) + "| " + str(dipanggil.get('status', 'rawat inap')).ljust(12) + "| " + str(dipanggil.get('pembayaran')).ljust(14) + "| " + str(dipanggil.get('kamar')).ljust(10) + "| " + str(dipanggil.get('petugas', '-')).ljust(20) + "| " + str(dipanggil.get('dokter', '-')))
    print("-" * 140)
    print(f'Pasien ini diperiksa oleh Dokter: {nama_dokter} ({dipanggil["poli"]})')
    print('Selesai diperiksa')
    while True:
        pulang = input('Apakah pasien sudah boleh pulang? (ya/tidak): ').lower()
        if pulang == 'ya':
            dipanggil['status'] = 'Pulang'
            print('\n== PEMBAYARAN TAGIHAN SAAT PULANG ==')
            print("Nama".ljust(12) + "| Kamar".ljust(10) + "| Metode".ljust(14) + "| Petugas".ljust(20) + "| Dokter")
            print("-" * 80)
            print(str(dipanggil['nama']).ljust(12) + "| " + str(dipanggil['kamar']).ljust(10) + "| " + str(dipanggil['pembayaran']).ljust(14) + "| " + str(dipanggil.get('petugas', '-')).ljust(20) + "| " + str(dipanggil.get('dokter', '-')))
            print("-" * 80)
            if dipanggil['pembayaran'] == 'BPJS':
                dipanggil['biaya'] = 0
                dipanggil['status_bayar'] = 'Lunas - Ditanggung BPJS'
                print('\n== HASIL PEMBAYARAN ==')
                print("Nama".ljust(12) + "| Total Tagihan".ljust(16) + "| Status Bayar")
                print("-" * 60)
                print(str(dipanggil['nama']).ljust(12) + "| " + str("Rp0").ljust(16) + "| Lunas - Ditanggung BPJS")
                print('Total tagihan: Rp0 (Gratis - Ditanggung BPJS)')
            else:
                while True:
                    try:
                        tagihan = int(input('Masukkan total tagihan selama dirawat (minimal 500000): '))
                        if tagihan < 500000:
                            print('Tagihan minimal Rp500000!')
                        else:
                            dipanggil['biaya'] = tagihan
                            dipanggil['status_bayar'] = 'Lunas'
                            print('\n== HASIL PEMBAYARAN ==')
                            print("Nama".ljust(12) + "| Total Tagihan".ljust(16) + "| Status Bayar")
                            print("-" * 60)
                            print(str(dipanggil['nama']).ljust(12) + "| " + str("Rp " + str(tagihan)).ljust(16) + "| Lunas")
                            print('Pembayaran berhasil!')
                            break
                    except ValueError:
                        print('Masukkan nominal menggunakan angka!')
            antrian.remove(dipanggil)
            print(dipanggil['nama'], 'boleh pulang!')
            break
        elif pulang == 'tidak':
            dipanggil['status'] = 'rawat inap'
            print('== PASIEN MASIH RAWAT INAP ==')
            print("Nama".ljust(12) + "| Status".ljust(12) + "| Kamar".ljust(10) + "| Dokter")
            print("-" * 50)
            print(str(dipanggil['nama']).ljust(12) + "| " + str('rawat inap').ljust(12) + "| " + str(dipanggil['kamar']).ljust(10) + "| " + str(dipanggil.get('dokter','-')))
            print('Pasien tetap berada dalam antrian')
            break
        else:
            print('Jawab ya / tidak aja!')

def tampilkan_petugas():
    print('== DAFTAR PETUGAS JAGA ==')
    print("Shift".ljust(10) + "| Jam Jaga".ljust(16) + "| Nama Petugas")
    print("-" * 45)
    print("Pagi".ljust(10) + "| 07.00 - 14.00".ljust(16) + "| " + ', '.join(shift_petugas['pagi']))
    print("Siang".ljust(10) + "| 14.00 - 21.00".ljust(16) + "| " + ', '.join(shift_petugas['siang']))
    print("Malam".ljust(10) + "| 21.00 - 07.00".ljust(16) + "| " + ', '.join(shift_petugas['malam']))
    print("-" * 45)
    print('\n== DAFTAR DOKTER PER POLI ==')
    print("Poli".ljust(16) + "| Dokter")
    print("-" * 30)
    for poli, dokter in dokter_per_poli.items():
        print(str(poli).ljust(16) + "| " + str(dokter))

def ganti_petugas():
    tampilkan_petugas()
    print('Shift mana yang mau diganti?')
    print("Pilihan".ljust(10) + "| Shift")
    print("-" * 28)
    print("1".ljust(10) + "| Pagi")
    print("2".ljust(10) + "| Siang")
    print("3".ljust(10) + "| Malam")
    print("-" * 28)
    pilih_shift = input('Pilih (1/2/3): ')
    if pilih_shift == '1':
        shift = 'pagi'
    elif pilih_shift == '2':
        shift = 'siang'
    elif pilih_shift == '3':
        shift = 'malam'
    else:
        print('Pilihan tidak tersedia!')
        return
    nama_baru = input(f'Masukkan nama petugas baru untuk shift {shift}: ')
    if nama_baru == '':
        print('Nama tidak boleh kosong!')
        return
    shift_petugas[shift] = [nama_baru]
    print('== HASIL GANTI PETUGAS ==')
    print("Shift".ljust(10) + "| Petugas Baru")
    print("-" * 30)
    print(str(shift).ljust(10) + "| " + str(nama_baru))
    tampilkan_petugas()

def petugas_yang_jaga():
    print('== PETUGAS YANG JAGA SAAT INI ==')
    print("Pilihan".ljust(10) + "| Shift".ljust(10) + "| Nama Petugas")
    print("-" * 40)
    print("1".ljust(10) + "| Pagi".ljust(10) + "| " + ', '.join(shift_petugas['pagi']))
    print("2".ljust(10) + "| Siang".ljust(10) + "| " + ', '.join(shift_petugas['siang']))
    print("3".ljust(10) + "| Malam".ljust(10) + "| " + ', '.join(shift_petugas['malam']))
    print("-" * 40)
    while True:
        pilih = input('Pilih shift yang sedang jaga (1/2/3): ')
        if pilih == '1':
            return f"{', '.join(shift_petugas['pagi'])} (Shift Pagi)"
        elif pilih == '2':
            return f"{', '.join(shift_petugas['siang'])} (Shift Siang)"
        elif pilih == '3':
            return f"{', '.join(shift_petugas['malam'])} (Shift Malam)"
        else:
            print('Pilihan tidak tersedia!')


keluar_program = False
while not keluar_program:
    role_login, user_login = login()
    while True:
        print(f'\n===== MENU RESEPSIONIS [ {role_login.upper()} - {user_login} ] =====')
        print("No".ljust(4) + "| Menu")
        print("-" * 32)
        if role_login == 'admin':
            menu_boleh = ['1','2','3','4','5','6','7','8','9']
        elif role_login == 'resepsionis':
            menu_boleh = ['1','2','3','4','5','6','8','9']
        elif role_login == 'dokter':
            menu_boleh = ['2','5','6','8','9']
        semua_menu = {
            '1': 'Tambah Pasien',
            '2': 'Lihat Daftar Antrian',
            '3': 'Update Data Pasien',
            '4': 'Hapus Data Pasien',
            '5': 'Mulai Pemeriksaan',
            '6': 'Lihat Petugas Jaga & Dokter',
            '7': 'Ganti Petugas Shift (Khusus Admin)',
            '8': 'Ganti Akun / Logout',
            '9': 'Keluar Program'
        }
        for kode in menu_boleh:
            print(kode.ljust(4) + "| " + semua_menu[kode])
        print("-" * 32)
        pilih = input('Pilih menu: ')
        if pilih not in menu_boleh:
            print('Kamu gak punya akses ke menu itu! Role kamu:', role_login)
            continue
        if pilih == '1':
            tambah_pasien()
        elif pilih == '2':
            tampilkan_antrian()
        elif pilih == '3':
            update_pasien()
        elif pilih == '4':
            hapus_pasien()
        elif pilih == '5':
            mulai_pemeriksaan(user_login, role_login)
        elif pilih == '6':
            tampilkan_petugas()
        elif pilih == '7':
            ganti_petugas()
        elif pilih == '8':
            print('Logout berhasil! Balik ke halaman Login...')
            break
        elif pilih == '9':
            print('Terima kasih! jaga kesehatan yaa.')
            keluar_program = True
            break