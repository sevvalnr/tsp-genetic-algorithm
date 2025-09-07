# TSP Solver with Genetic Algorithm

Genetic Algorithm implementation for solving Traveling Salesman Problem using DEAP library.

## Quick Start

```bash
pip install deap matplotlib pandas numpy
python src/main.py
```

##  Features
- Genetic Algorithm with DEAP
- Ordered Crossover & Shuffle Mutation
- Tournament Selection
- Route visualization
- CSV city input support

## Algorithm Parameters
- Population: 100 | Generations: 200
- Crossover: 70% | Mutation: 20%

## Structure
```
├── src/
│   ├── main.py     # Main execution
│   ├── tsp.py      # TSP calculations  
│   └── ga.py       # GA toolbox
├── data/cities.csv # City coordinates
└── results/        # Output visualization
```

## Usage
1. Add city coordinates to `data/cities.csv`:
   ```csv
   60,200
   180,200
   80,180
   140,180
   ```

2. Run: `python src/main.py`
3. Check `results/best_path.png` for visualization

## Example Result
- **Test**: 4 cities
- **Best Distance**: 253.01
- **Status**: ✅ Optimal solution found

---

# Genetik Algoritma ile TSP Çözücüsü

DEAP kütüphanesi kullanarak Gezgin Satıcı Problemi için Genetik Algoritma implementasyonu.

##  Hızlı Başlangıç

```bash
pip install deap matplotlib pandas numpy
python src/main.py
```

## Özellikler
- DEAP ile Genetik Algoritma
- Sıralı Çaprazlama & Karıştırma Mutasyonu
- Turnuva Seçimi
- Rota görselleştirmesi
- CSV şehir girişi desteği

## Algoritma Parametreleri
- Popülasyon: 100 | Nesil: 200
- Çaprazlama: %70 | Mutasyon: %20

##  Kullanım
1. `data/cities.csv` dosyasına şehir koordinatları ekleyin
2. `python src/main.py` çalıştırın
3. Sonuç için `results/best_path.png` kontrol edin

##  Örnek Sonuç
- **Test**: 4 şehir
- **En İyi Mesafe**: 253.01  
- **Durum**: ✅ Optimal çözüm bulundu