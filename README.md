# Python-Chess

*[Türkçe ↓](#türkçe)*

**Chess with the full rules of movement in golfed Python: FideLite L1 in 974 bytes, L2 in 1213.**
Every move FIDE allows, no move it forbids, and the same screen, byte for byte, as the JavaScript programs in `test/ref/`.

| Version | Rules | Python | JavaScript, terminal | Rust |
|---|---|---|---|---|
| **L1** | all moves, check, castling, en passant, promotion to any piece, mate, stalemate | **974 B** | 1191 B | 1782 B |
| **L2** (noblocked) | L1 + threefold repetition, 50-move rule, insufficient material | **1213 B** | 1438 B | 2201 B |

All three columns are whole programs with the same screen, measured with `wc -c`. L2 is [FideLite](https://github.com/cuneytinan/FideLite) L2 without its blocked-position detector, and it ends at the third repetition (`3R`) and after 50 moves (`50`) instead of `5R` and `75`. FIDE lets a player claim these two draws; there are no claims here, so the program ends the game itself. `IM` means insufficient material: only kings, one knight, or bishops all on one square colour.

**Quick start:** `python3 l2.py`, then type `e2e4` and press Enter. Promotion: `e7e8n` (`r`, `b`, `n`; anything else is a queen). Needs Python 3.12 or newer, no packages. An illegal or unreadable line is ignored. Ctrl-D ends the program with an `EOFError` message.

## How it works

The board is one string, always seen from the side of the player to move, whose pieces are in upper case. After a move the string is reversed and its case swapped, so the code only ever plays "White, moving up".

```
abcdefgh0 8rnbqkbnr8 7pppppppp7 6--------6 ... 1RNBQKBNR1 0abcdefgh
```

(The spaces are only for reading.) Rows are 10 cells wide. The rank digits on both sides stop sliding pieces and are also what the screen shows; the file letters at both ends name the squares.

| Name | Job |
|---|---|
| `g(b,i,f)` | may the piece on `i` go to `f`, king safety aside; returns `i`, or the rook's square for castling |
| `H(b)` | does the player to move attack the enemy king |
| `l(i,f)` | the state after a fully legal move, or a false value |
| `b`, `V`, `B` | the board, its case-swapped copy, the copy shown on screen |
| `e` | en passant square |
| `T`, `U` (L1) | squares touched by the player to move, and by the opponent, for castling |
| `c`, `Q` (L2) | rook corners that can still castle; positions since the last capture or pawn move |

| Expression | What it does |
|---|---|
| `b[...]<D` | the path is empty: a short run of `-` sorts before eight of them |
| `"BRQQ"[s%3%2+d%s*4::2]` | who slides in step `s`: `RQ` for 1 and 10, `BQ` for 9 and 11, nobody if `s` does not divide the distance |
| `d==1231//s%23` | the knight distances 8, 12, 19, 21 from the steps 1, 9, 10, 11 |
| `b[i]+b[f]*d=="K--"` | a king, an empty target and a distance of 2, in one comparison |
| `n[i+(G-i+1)//4]="r"` | puts the castled rook in place; harmless for any other move |
| `max(b,V)` | the copy with lower-case file letters, which is the one to show |
| `k:=(b,c,A)` (L2) | position key. `A` lists the legal moves, so an en passant square counts only when the capture is really legal |

## Verification

`test/run.sh [games]` needs `python3`, `node` and `rustc`. Last results:

| Check | Result |
|---|---|
| 284 edge positions, every legal move and what follows it | 284/284 for both |
| perft, six chessprogramming.org positions, depth 3 or 4 | 6/6 for both |
| targeted games, compared with the JavaScript screens | 28/28 for both |
| random games, L2 | 40/40: 27 `IM`, 4 `SM`, 3 `B#`, 3 `W#`, 2 `3R`, 1 `50` |
| random games, L1 | 14/14: 2 mates, 2 stalemates, 10 cut off |
| typed texts that are not a square, 4701 of them, in 60 positions | none accepted, for both |

One known difference: the JavaScript builds with typed moves take some texts that are not squares, such as `i1` for `a2`. The Python versions ignore them.

---

# Türkçe

**Golflenmiş Python ile hareket kuralları tam satranç: FideLite L1 974 bayt, L2 1213 bayt.**
FIDE'nin izin verdiği her hamle var, yasakladığı hiçbiri yok; ekran `test/ref/` içindeki JavaScript programlarıyla bayt bayt aynı.

| Sürüm | Kurallar | Python | JavaScript, terminal | Rust |
|---|---|---|---|---|
| **L1** | bütün hamleler, şah, rok, geçerken alma, her taşa terfi, mat, pat | **974 B** | 1191 B | 1782 B |
| **L2** (noblocked) | L1 + üçlü tekrar, 50 hamle kuralı, yetersiz malzeme | **1213 B** | 1438 B | 2201 B |

Üç sütun da aynı ekranı basan tam programdır, `wc -c` ile ölçüldü. L2, [FideLite](https://github.com/cuneytinan/FideLite) L2'nin kilitli pozisyon dedektörü olmayan hâlidir ve oyunu `5R` ile `75` yerine üçüncü tekrarda (`3R`) ve 50 hamlede (`50`) bitirir. FIDE'de bu iki beraberliği oyuncu talep eder; burada talep yok, oyunu program bitirir. `IM` yetersiz malzemedir: yalnız şahlar, tek at ya da hepsi aynı renk karede filler.

**Başlangıç:** `python3 l2.py`, sonra `e2e4` yazıp Enter. Terfi: `e7e8n` (`r`, `b`, `n`; başka her şey vezir). Python 3.12 ya da yenisi gerekir, paket gerekmez. Yasa dışı ya da okunamayan satır yok sayılır. Ctrl-D programı `EOFError` mesajıyla bitirir.

## Nasıl çalışıyor

Tahta tek bir metindir ve hep sıradaki oyuncunun gözünden, onun taşları büyük harfle tutulur. Hamleden sonra metin ters çevrilir, harf büyüklükleri değiştirilir. Böylece kod yalnızca "yukarı giden beyaz"ı oynar.

```
abcdefgh0 8rnbqkbnr8 7pppppppp7 6--------6 ... 1RNBQKBNR1 0abcdefgh
```

(Boşluklar yalnızca okumak için.) Satırlar 10 hücre genişliğindedir. İki yandaki yatay numaraları hem kayan taşları durdurur hem ekranda görünür; iki uçtaki dikey harfleri karelere ad verir.

| Ad | Görevi |
|---|---|
| `g(b,i,f)` | `i`'deki taş `f`'ye gidebilir mi (şah güvenliği hariç); `i`'yi, rokta kalenin karesini döndürür |
| `H(b)` | sıradaki oyuncu rakip şaha saldırıyor mu |
| `l(i,f)` | tam yasal hamleden sonraki durum, değilse yanlış değer |
| `b`, `V`, `B` | tahta, harfleri değişmiş kopyası, ekranda gösterilen kopya |
| `e` | geçerken alma karesi |
| `T`, `U` (L1) | rok için: sıradaki oyuncunun ve rakibin dokunduğu kareler |
| `c`, `Q` (L2) | rok hakkı süren kale köşeleri; son taş alma ya da piyon hamlesinden beri pozisyonlar |

| İfade | Ne yapar |
|---|---|
| `b[...]<D` | yol boş: kısa bir `-` dizisi, sekiz tanesinden önce sıralanır |
| `"BRQQ"[s%3%2+d%s*4::2]` | `s` adımıyla kim kayar: 1 ve 10 için `RQ`, 9 ve 11 için `BQ`, `s` uzaklığı bölmüyorsa hiç kimse |
| `d==1231//s%23` | 1, 9, 10, 11 adımlarından atın uzaklıkları: 8, 12, 19, 21 |
| `b[i]+b[f]*d=="K--"` | tek karşılaştırmada: şah, boş hedef ve 2 uzaklık |
| `n[i+(G-i+1)//4]="r"` | roktaki kaleyi yerine koyar; başka hamlelerde zararsızdır |
| `max(b,V)` | dikey harfleri küçük olan kopya, yani ekranda gösterilecek olan |
| `k:=(b,c,A)` (L2) | pozisyon anahtarı. `A` yasal hamleleri tutar, bu yüzden geçerken alma karesi yalnızca alış gerçekten yasalsa sayılır |

## Doğrulama

`test/run.sh [oyun sayısı]` için `python3`, `node` ve `rustc` gerekir. Son sonuçlar:

| Test | Sonuç |
|---|---|
| 284 kenar pozisyonu, her yasal hamle ve sonrası | ikisinde de 284/284 |
| perft, chessprogramming.org'dan altı pozisyon, derinlik 3 ya da 4 | ikisinde de 6/6 |
| hedefli oyunlar, JavaScript ekranlarıyla karşılaştırma | ikisinde de 28/28 |
| rastgele oyunlar, L2 | 40/40: 27 `IM`, 4 `SM`, 3 `B#`, 3 `W#`, 2 `3R`, 1 `50` |
| rastgele oyunlar, L1 | 14/14: 2 mat, 2 pat, 10 yarıda kesilen |
| kare olmayan 4701 yazı, 60 pozisyonda | ikisi de hiçbirini kabul etmedi |

Bilinen tek fark: hamlenin yazıldığı JavaScript sürümleri kare olmayan bazı yazıları kabul ediyor, örneğin `i1`'i `a2` sayıyor. Python sürümleri bunları yok sayıyor.
