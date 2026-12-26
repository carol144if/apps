// Mondtage für die Monatsseiten, mit derselben Rechnung wie in der App (lib/garten/mond.dart).
//
// Aufruf im App-Repo (carol144if/gaertnermond):
//   cp ../apps/_werkzeug/gaertnermond_mondtage.dart lib/garten/
//   TZ=Europe/Vienna dart run lib/garten/gaertnermond_mondtage.dart 2027
//   rm lib/garten/gaertnermond_mondtage.dart
//
// Die Ausgabe passt direkt in MONDDATEN in gaertnermond_ratgeber.py.
import 'mond.dart';

void main(List<String> args) {
  final jahr = int.parse(args.first);
  final winter = DateTime(jahr, 1, 15).timeZoneOffset, sommer = DateTime(jahr, 7, 15).timeZoneOffset;
  if (winter.inHours != 1 || sommer.inHours != 2) {
    throw StateError('Falsche Zeitzone: mit TZ=Europe/Vienna aufrufen, sonst rutschen Tage.');
  }
  const kuerzel = {Element.wurzel: 'W', Element.blatt: 'B', Element.bluete: 'L', Element.frucht: 'F'};
  for (var monat = 1; monat <= 12; monat++) {
    final tage = [
      for (var t = 1; t <= DateTime(jahr, monat + 1, 0).day; t++) mondTag(DateTime(jahr, monat, t)),
    ];
    String mit(Mondphase p) => tage.where((t) => t.phase == p).map((t) => t.datum.day).join(', ');
    print('($jahr, $monat): "${tage.map((t) => kuerzel[t.element]).join()}" '
        'Neumond ${mit(Mondphase.neumond)}, Vollmond ${mit(Mondphase.vollmond)}');
  }
}
