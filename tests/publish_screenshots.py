from pathlib import Path
p=Path("README.md")
s=p.read_text(encoding="utf-8")
start="<!-- SCREENSHOTS:START -->"
end="<!-- SCREENSHOTS:END -->"
items=[("01-beranda.jpg","1. Beranda — pilih pemandu dan usia"),("02-angka.jpg","2. Dunia Angka"),("03-huruf.jpg","3. Dunia Huruf"),("04-bentuk.jpg","4. Warna dan Bentuk"),("05-pola.jpg","5. Logika dan Puzzle"),("06-daya-ingat-amati.jpg","6. Daya Ingat — amati gambar"),("06-memori.jpg","7. Daya Ingat — jawab"),("07-emosi.jpg","8. Mengenal Emosi"),("08-motorik.jpg","9. Menjiplak Garis"),("09-kreatif.jpg","10. Studio Kreativitas"),("10-laporan-orang-tua.jpg","11. Ruang Orang Tua"),("11-hp.jpg","12. Tampilan HP (emulasi Chromium)"),("12-peta-level.jpg","13. Peta 10 level terkunci"),("13-level-terbuka.jpg","14. Level berikutnya terbuka"),("14-level-ulang.jpg","15. Ulangi level jika belum lulus")]
for f,title in items:
    assert (Path("docs/screenshots")/f).is_file(), f
section=start+"\nScreenshot aktual dari pengujian Chromium otomatis; data laporan merupakan data uji, bukan hasil anak.\n\n"+"\n\n".join("#### "+title+"\n\n![ "+title+" ](docs/screenshots/"+f+")" for f,title in items)+"\n"+end
a=s.index(start);b=s.index(end)+len(end)
p.write_text(s[:a]+section+s[b:],encoding="utf-8")
