package com.example.speedkotlin

import android.app.Activity
import android.os.Bundle
import android.util.Log
import android.widget.Button
import android.widget.LinearLayout

class MainActivity : Activity() {

    private fun exit() {
        Log.d("MY_TIMER", "APP_FERTIG")
        finish()
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        exit()

        val layout = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = android.view.Gravity.CENTER
        }

        val button = Button(this).apply {
            text = "Exit"
            setOnClickListener {
                exit()
            }
        }

        layout.addView(button)
        setContentView(layout)
    }
}