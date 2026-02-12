package com.example.aula01

interface Platform {
    val name: String
}

expect fun getPlatform(): Platform