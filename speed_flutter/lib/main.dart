import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

void main() {
  runApp(const MainApp());
}

class MainApp extends StatelessWidget {
  const MainApp({super.key});

  void exit() {
    print("APP_FERTIG");
    SystemNavigator.pop();
  }

  @override
  Widget build(BuildContext context) {
    exit();

    return MaterialApp(
      home: Scaffold(
        body: Center(
          child: ElevatedButton(
            onPressed: () {
              exit();
            },
            child: Text("Exit"),
          ),
        ),
      ),
    );
  }
}
