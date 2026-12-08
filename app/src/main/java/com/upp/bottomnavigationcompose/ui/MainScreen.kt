package com.upp.bottomnavigationcompose.ui

import androidx.compose.animation.Crossfade
import androidx.compose.animation.core.tween
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Notifications
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material.icons.outlined.Home
import androidx.compose.material.icons.outlined.Notifications
import androidx.compose.material.icons.outlined.Settings
import androidx.compose.material3.Badge
import androidx.compose.material3.BadgedBox
import androidx.compose.material3.CenterAlignedTopAppBar
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.tooling.preview.Preview
import com.upp.bottomnavigationcompose.model.BottomNavState
import com.upp.bottomnavigationcompose.model.NavItem
import com.upp.bottomnavigationcompose.ui.pages.HomePage
import com.upp.bottomnavigationcompose.ui.pages.NotificationPage
import com.upp.bottomnavigationcompose.ui.pages.SettingsPage
import com.upp.bottomnavigationcompose.ui.theme.BottomNavigationComposeTheme

/**
 * Pantalla principal contenedora que ensambla Scaffold, TopAppBar,
 * NavigationBar (Material Design 3) con BadgedBox y ContentScreen.
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun MainScreen(
    uiState: BottomNavState,
    onSelectTab: (Int) -> Unit,
    onMarkNotificationRead: (Int) -> Unit,
    onMarkAllRead: () -> Unit,
    onAddSampleNotification: () -> Unit,
    onResetNotifications: () -> Unit,
    onToggleDarkMode: (Boolean) -> Unit,
    onToggleBadges: (Boolean) -> Unit,
    onToggleAlwaysShowLabels: (Boolean) -> Unit,
    modifier: Modifier = Modifier
) {
    val navItemList = listOf(
        NavItem(
            label = "Inicio",
            selectedIcon = Icons.Filled.Home,
            unselectedIcon = Icons.Outlined.Home,
            badgeCount = 0
        ),
        NavItem(
            label = "Notificaciones",
            selectedIcon = Icons.Filled.Notifications,
            unselectedIcon = Icons.Outlined.Notifications,
            badgeCount = uiState.effectiveBadgeCount
        ),
        NavItem(
            label = "Ajustes",
            selectedIcon = Icons.Filled.Settings,
            unselectedIcon = Icons.Outlined.Settings,
            badgeCount = 0
        )
    )

    val currentTitle = navItemList.getOrNull(uiState.selectedIndex)?.label ?: "Inicio"

    Scaffold(
        modifier = modifier.fillMaxSize(),
        topBar = {
            CenterAlignedTopAppBar(
                title = {
                    Text(
                        text = "UPP · $currentTitle",
                        style = MaterialTheme.typography.titleLarge
                    )
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primary,
                    titleContentColor = MaterialTheme.colorScheme.onPrimary
                )
            )
        },
        bottomBar = {
            NavigationBar {
                navItemList.forEachIndexed { index, navItem ->
                    val isSelected = uiState.selectedIndex == index
                    NavigationBarItem(
                        selected = isSelected,
                        onClick = { onSelectTab(index) },
                        alwaysShowLabel = uiState.alwaysShowLabels,
                        icon = {
                            BadgedBox(
                                badge = {
                                    if (navItem.badgeCount > 0) {
                                        Badge {
                                            Text(text = navItem.badgeCount.toString())
                                        }
                                    }
                                }
                            ) {
                                Icon(
                                    imageVector = if (isSelected) {
                                        navItem.selectedIcon
                                    } else {
                                        navItem.unselectedIcon
                                    },
                                    contentDescription = navItem.label
                                )
                            }
                        },
                        label = {
                            Text(text = navItem.label)
                        }
                    )
                }
            }
        }
    ) { innerPadding ->
        ContentScreen(
            modifier = Modifier.padding(innerPadding),
            uiState = uiState,
            onSelectTab = onSelectTab,
            onMarkNotificationRead = onMarkNotificationRead,
            onMarkAllRead = onMarkAllRead,
            onAddSampleNotification = onAddSampleNotification,
            onResetNotifications = onResetNotifications,
            onToggleDarkMode = onToggleDarkMode,
            onToggleBadges = onToggleBadges,
            onToggleAlwaysShowLabels = onToggleAlwaysShowLabels
        )
    }
}

/**
 * Conmutador de contenido principal sincronizado con el indice de NavigationBar.
 */
@Composable
fun ContentScreen(
    modifier: Modifier = Modifier,
    uiState: BottomNavState,
    onSelectTab: (Int) -> Unit,
    onMarkNotificationRead: (Int) -> Unit,
    onMarkAllRead: () -> Unit,
    onAddSampleNotification: () -> Unit,
    onResetNotifications: () -> Unit,
    onToggleDarkMode: (Boolean) -> Unit,
    onToggleBadges: (Boolean) -> Unit,
    onToggleAlwaysShowLabels: (Boolean) -> Unit
) {
    Crossfade(
        targetState = uiState.selectedIndex,
        animationSpec = tween(durationMillis = 220),
        label = "BottomNavCrossfade",
        modifier = modifier
    ) { selectedIndex ->
        when (selectedIndex) {
            0 -> HomePage(
                unreadCount = uiState.unreadCount,
                darkModeEnabled = uiState.darkModeEnabled,
                onNavigateToNotifications = { onSelectTab(1) },
                onNavigateToSettings = { onSelectTab(2) }
            )
            1 -> NotificationPage(
                notifications = uiState.notifications,
                unreadCount = uiState.unreadCount,
                onMarkAsRead = onMarkNotificationRead,
                onMarkAllAsRead = onMarkAllRead,
                onAddSampleNotification = onAddSampleNotification,
                onResetNotifications = onResetNotifications
            )
            2 -> SettingsPage(
                darkModeEnabled = uiState.darkModeEnabled,
                showBadges = uiState.showBadges,
                alwaysShowLabels = uiState.alwaysShowLabels,
                onToggleDarkMode = onToggleDarkMode,
                onToggleBadges = onToggleBadges,
                onToggleAlwaysShowLabels = onToggleAlwaysShowLabels
            )
        }
    }
}

@Preview(showBackground = true, name = "Inicio - Modo Claro")
@Composable
fun MainScreenHomePreview() {
    BottomNavigationComposeTheme(darkTheme = false) {
        MainScreen(
            uiState = BottomNavState(selectedIndex = 0),
            onSelectTab = {},
            onMarkNotificationRead = {},
            onMarkAllRead = {},
            onAddSampleNotification = {},
            onResetNotifications = {},
            onToggleDarkMode = {},
            onToggleBadges = {},
            onToggleAlwaysShowLabels = {}
        )
    }
}

@Preview(showBackground = true, name = "Notificaciones - Badge 5")
@Composable
fun MainScreenNotificationsPreview() {
    BottomNavigationComposeTheme(darkTheme = false) {
        MainScreen(
            uiState = BottomNavState(selectedIndex = 1),
            onSelectTab = {},
            onMarkNotificationRead = {},
            onMarkAllRead = {},
            onAddSampleNotification = {},
            onResetNotifications = {},
            onToggleDarkMode = {},
            onToggleBadges = {},
            onToggleAlwaysShowLabels = {}
        )
    }
}

@Preview(showBackground = true, name = "Ajustes - Modo Oscuro")
@Composable
fun MainScreenSettingsDarkPreview() {
    BottomNavigationComposeTheme(darkTheme = true) {
        MainScreen(
            uiState = BottomNavState(selectedIndex = 2, darkModeEnabled = true),
            onSelectTab = {},
            onMarkNotificationRead = {},
            onMarkAllRead = {},
            onAddSampleNotification = {},
            onResetNotifications = {},
            onToggleDarkMode = {},
            onToggleBadges = {},
            onToggleAlwaysShowLabels = {}
        )
    }
}
