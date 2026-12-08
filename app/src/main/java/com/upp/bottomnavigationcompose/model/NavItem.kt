package com.upp.bottomnavigationcompose.model

import androidx.compose.ui.graphics.vector.ImageVector

/**
 * Modelo de cada destino de la barra de navegacion inferior (NavigationBar).
 * Sigue la arquitectura declarativa de Material Design 3 con soporte para
 * icono activo/inactivo y contador dinamico de insignias (Badge).
 */
data class NavItem(
    val label: String,
    val selectedIcon: ImageVector,
    val unselectedIcon: ImageVector,
    val badgeCount: Int = 0
)

/**
 * Modelo inmutable de una notificacion academica mostrada en NotificationPage.
 */
data class NotificationMessage(
    val id: Int,
    val title: String,
    val description: String,
    val timestamp: String,
    val category: String,
    val isRead: Boolean = false
)

/**
 * Estado unidireccional (UDF) de la pantalla principal con barra de navegacion inferior.
 */
data class BottomNavState(
    val selectedIndex: Int = 0,
    val notifications: List<NotificationMessage> = defaultNotifications(),
    val darkModeEnabled: Boolean = false,
    val showBadges: Boolean = true,
    val alwaysShowLabels: Boolean = true
) {
    val unreadCount: Int
        get() = notifications.count { !it.isRead }

    val effectiveBadgeCount: Int
        get() = if (showBadges) unreadCount else 0

    fun selectTab(index: Int, tabCount: Int = 3): BottomNavState {
        val safeIndex = index.coerceIn(0, (tabCount - 1).coerceAtLeast(0))
        return copy(selectedIndex = safeIndex)
    }

    fun markAsRead(notificationId: Int): BottomNavState = copy(
        notifications = notifications.map { item ->
            if (item.id == notificationId) item.copy(isRead = true) else item
        }
    )

    fun markAllAsRead(): BottomNavState = copy(
        notifications = notifications.map { it.copy(isRead = true) }
    )

    fun addSampleNotification(): BottomNavState {
        val nextId = (notifications.maxOfOrNull { it.id } ?: 0) + 1
        val newItem = NotificationMessage(
            id = nextId,
            title = "Aviso de prueba #$nextId",
            description = "Notificacion generada en tiempo real para validar el componente BadgedBox.",
            timestamp = "Ahora",
            category = "Prueba",
            isRead = false
        )
        return copy(notifications = listOf(newItem) + notifications)
    }

    fun resetNotifications(): BottomNavState = copy(
        notifications = defaultNotifications()
    )

    companion object {
        fun defaultNotifications(): List<NotificationMessage> = listOf(
            NotificationMessage(
                id = 1,
                title = "Practica 8 publicada en Classroom",
                description = "Implementa la barra de navegacion inferior con NavigationBar y Material 3.",
                timestamp = "Hace 10 min",
                category = "Tarea"
            ),
            NotificationMessage(
                id = 2,
                title = "Revision de arquitectura Compose",
                description = "Verifica el uso de Scaffold, innerPadding y rememberSaveable para conservar la pestana.",
                timestamp = "Hace 35 min",
                category = "Revision"
            ),
            NotificationMessage(
                id = 3,
                title = "Aviso de grupo TIID 4-02",
                description = "Recuerda adjuntar el reporte tecnico en PDF con portada e indices dinamicos.",
                timestamp = "Hace 2 h",
                category = "UPP"
            ),
            NotificationMessage(
                id = 4,
                title = "Actualizacion Compose BOM 2026.02.01",
                description = "Componentes BadgedBox y NavigationBarItem actualizados a Material Design 3.",
                timestamp = "Ayer",
                category = "SDK"
            ),
            NotificationMessage(
                id = 5,
                title = "Sincronizacion con GitHub",
                description = "Publica el proyecto completo de Android Studio junto con la documentacion tecnica.",
                timestamp = "Ayer",
                category = "Git"
            )
        )
    }
}
