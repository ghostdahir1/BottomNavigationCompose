package com.upp.bottomnavigationcompose

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import com.upp.bottomnavigationcompose.model.BottomNavState
import com.upp.bottomnavigationcompose.ui.MainScreen
import com.upp.bottomnavigationcompose.ui.theme.BottomNavigationComposeTheme

/**
 * Actividad principal de la Practica 8: Barra de Navegacion Inferior con Jetpack Compose.
 * Universidad Politecnica de Pachuca - Desarrollo de Aplicaciones Moviles (TIID 4-02).
 */
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            BottomNavigationApp()
        }
    }
}

@Composable
fun BottomNavigationApp() {
    var selectedIndex by rememberSaveable { mutableIntStateOf(0) }
    var darkModeEnabled by rememberSaveable { mutableStateOf(false) }
    var showBadges by rememberSaveable { mutableStateOf(true) }
    var alwaysShowLabels by rememberSaveable { mutableStateOf(true) }
    var notifications by remember { mutableStateOf(BottomNavState.defaultNotifications()) }

    val uiState = BottomNavState(
        selectedIndex = selectedIndex,
        notifications = notifications,
        darkModeEnabled = darkModeEnabled,
        showBadges = showBadges,
        alwaysShowLabels = alwaysShowLabels
    )

    BottomNavigationComposeTheme(darkTheme = uiState.darkModeEnabled) {
        MainScreen(
            uiState = uiState,
            onSelectTab = { index ->
                selectedIndex = uiState.selectTab(index).selectedIndex
            },
            onMarkNotificationRead = { id ->
                notifications = uiState.markAsRead(id).notifications
            },
            onMarkAllRead = {
                notifications = uiState.markAllAsRead().notifications
            },
            onAddSampleNotification = {
                notifications = uiState.addSampleNotification().notifications
            },
            onResetNotifications = {
                notifications = uiState.resetNotifications().notifications
            },
            onToggleDarkMode = { enabled -> darkModeEnabled = enabled },
            onToggleBadges = { enabled -> showBadges = enabled },
            onToggleAlwaysShowLabels = { enabled -> alwaysShowLabels = enabled }
        )
    }
}
