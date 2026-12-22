# KROQ Reference Analyzer

Compare a stereo mix against a reference in REAPER. One JSFX file, three audio slots and a built-in spectral target. No installer, accounts, external libraries or network access.

**0.1.0 · Beta · GPL-3.0-only** · [Download the JSFX](https://raw.githubusercontent.com/kroq86/kroq-reference-analyzer/main/KROQ_Reference_Analyzer.jsfx) · [Инструкция на русском](#инструкция-на-русском)

## First comparison

1. In REAPER, choose **Options → Show REAPER resource path in explorer/finder**. Save the raw JSFX in **Effects**. Keep the `.jsfx` extension. Refresh the FX browser with F5 or restart REAPER.
2. Add **JS: KROQ Reference Analyzer** last on the stereo master, after the limiter. Leave the effect at 100% wet. Open its window.
3. Loop a representative section of your mix. Start with **Broad** to see four ranges. Switch to **Fine** for 28 one-third-octave bands at 44.1 kHz or higher. Hover over the plot to read a difference.
4. To use your own reference, pick an empty numbered slot and drop a local audio file onto the graph. A drop on a selected numbered slot replaces that slot on success. With FFDP selected, the first empty slot is used. Use a short chorus or riff with a similar arrangement. WAV is the tested format.
5. Wait for **Audio** and play at least three seconds of your mix. **Hold B to listen** with the mouse. Release to hear A. Each press starts the clip from its beginning while the mix keeps playing. The clip loops independently of the project tempo. On a master insert B replaces the monitored audio. Release B and bypass the analyzer before export or live capture.
6. Change one thing in the mix, replay the same passage and listen again. For example, if Low mid stays orange, compare the bass and guitars around 200–400 Hz before cutting the entire master.

**FFDP** is a numerical profile from a 20-second preview excerpt of Five Finger Death Punch’s *Under and Over It*. It contains no music and cannot play B. No affiliation or endorsement is implied.

| Display | Interpretation |
| --- | --- |
| Teal band | Reference energy share with adjustable tolerance, initially ±3 dB. The band is a visual guide. |
| White, orange, blue | Mix inside, above or below the target range. Colors in Fine follow the right endpoint of each segment. |
| Mean spectral gap | Mean absolute difference in relative band energy, in dB. Smaller means a closer spectrum. Arrangement and playback position matter. |
| Loudness | K-weighted ungated stereo level. The mix uses a rolling 3 s window. REF uses the analyzed clip. This is unsuitable for gated program compliance. |
| Crest | Sample peak relative to stereo RMS, in dB. Higher values indicate more peak headroom relative to average power. |
| Side : Mid | Difference-to-sum power ratio in dB, clamped to ±60. More negative usually means a narrower image. Check mono separately. |

The tolerance and averaging buttons cycle their values. Averaging affects the mix spectrum only. The spectrum is normalized separately for each source. Increasing the master gain alone should not close a tonal gap. The gap always uses the fine bands, excluding bands below −50 dB relative power in both signals.

## Files and recall

- Import reads complete 16,384-sample frames at 44.1 kHz, up to 53 frames (19.69 s) from the beginning. Use mono or stereo files of at least 0.38 s. Other formats depend on the host decoder. Trim intros and silence first.
- A **Profile** slot recalls the numbers and filename when saved with the project. An **Audio** slot also has playback data in RAM. After reopening, drop the file onto the same slot to enable B again. No file paths or audio samples are written into the profile.
- Visual analysis supports 32–192 kHz, with fewer bands at low rates. B requires 44.1–192 kHz and normal playback. B matches the last measured mix loudness at the start of each audition, limited to 4× gain and 0.97 sample peak. This can leave a level difference. B uses linear interpolation, a 15 ms crossfade and a 150 ms UI timeout. It is an audition aid, not a mastering resampler.
- Keep the window open while comparing. Processing uses the input mix even during B. Close or remove the insert to stop comparing. Remove the JSFX file to uninstall.
- Tested on macOS in REAPER 7.73 at 48 kHz. This beta has limited host coverage. Other OSes, project recall and drag-and-drop combinations require further testing.

## Инструкция на русском

**Установка.** В REAPER открой **Options → Show REAPER resource path in explorer/finder**. Сохрани файл по ссылке вверху в папку **Effects** с расширением `.jsfx`. Обнови список эффектов клавишей F5. Добавь **KROQ Reference Analyzer** последним на мастер после лимитера. Оставь Wet на 100%.

**Первое сравнение**

1. Зацикли припев или рифф и нажми Play. На вкладке **FFDP** сразу виден профиль *Under and Over It*. Это только числа. Для прослушивания нужен свой файл.
2. Начни с **Broad**. Четыре полосы покажут, где искать разницу. Открой **Fine** и наведи мышь на график для точного диапазона и отклонения в дБ.
3. Бирюзовая область показывает референс с допуском ±3 дБ. Белая линия попадает в диапазон, оранжевая выходит выше, синяя ниже. Кнопка с секундами меняет сглаживание спектра.
4. Выбери **1 Empty** и перетащи WAV на график. Анализируются первые 19,69 с полных кадров. Лучше заранее вырезать похожий по аранжировке фрагмент без тишины. Слоты 2 и 3 подойдут для других треков. Новый файл заменяет содержимое выбранного слота.
5. Когда появится **Audio**, дай миксу поиграть три секунды. Зажми мышью **Hold B to listen** для прослушивания референса. Отпусти для возврата к миксу. При каждом нажатии B начинается сначала. Темп не синхронизируется. Для B нужна частота от 44,1 до 192 кГц. Перед экспортом отпусти B и отключи плагин.
6. Измени один параметр и послушай тот же участок. Например, при избытке низкой середины проверь бас и гитары по отдельности. Не переноси отклонение с графика прямо в настройки EQ.

Слева в каждой карточке показаны последние три секунды микса, справа — показатели фрагмента референса. **Loudness** показывает громкость, **Crest** — разницу между пиком и RMS, **Side : Mid** — соотношение боковой и центральной составляющих. **Mean spectral gap** показывает среднее расхождение по спектру. Это не оценка качества музыки.

При сохранении проекта остаются профили и имена файлов. После повторного открытия **Profile** позволяет визуально сравнивать треки. Для прослушивания снова перетащи файл в этот слот.

## Reproduce the meter check

Run `python3 tests/check.py scratch` from this repository with a fresh output directory. Python is needed only for this test. In REAPER use **Actions → Show action list → New action → Load ReaScript** and run the generated `meter.eel`. Its adjacent log should report PASS. The script extracts the release DSP, checks a 1 kHz tone with a 2:1 channel amplitude ratio, checks an opposite-polarity tone and verifies the built-in profile sum. It does not change the project.

For a host check, drop the generated `tone.wav` into an empty slot. Expect a peak at 1 kHz, about −22.0 LUFS, 5.1 dB crest and −9.5 dB Side/Mid. Keep monitoring quiet. Check release of B, a failed import, slot recall and a bypassed export separately before relying on a new host.

## Technical references

[REAPER JSFX functions](https://www.reaper.fm/sdk/js/advfunc.php) · [File handling](https://www.reaper.fm/sdk/js/file.php) · [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770/en) · [EBU Tech 3341](https://tech.ebu.ch/docs/tech/tech3341.pdf) · [De Man filter parameterization](https://github.com/csteinmetz1/pyloudnorm/blob/master/pyloudnorm/meter.py)

Copyright © 2026 KROQ. Distributed under [GNU GPL version 3](LICENSE).
