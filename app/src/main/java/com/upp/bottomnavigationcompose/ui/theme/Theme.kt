package com.upp.bottomnavigationcompose.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color

private val LightColors = lightColorScheme(
    primary = UppGuinda,
    onPrimary = Color.White,
    primaryContainer = UppGuindaContainer,
    onPrimaryContainer = OnUppGuindaContainer,
    secondary = UppGold,
    onSecondary = Color.White,
    secondaryContainer = UppGoldContainer,
    onSecondaryContainer = OnUppGoldContainer,
    tertiary = UppTeal,
    onTertiary = Color.White,
    tertiaryContainer = UppTealContainer,
    background = LightBackground,
    onBackground = Color(0xFF1F1A1C),
    surface = LightSurface,
    onSurface = Color(0xFF1F1A1C),
    surfaceVariant = LightSurfaceVariant,
    onSurfaceVariant = Color(0xFF514348)
)

private val DarkColors = darkColorScheme(
    primary = DarkPrimary,
    onPrimary = DarkOnPrimary,
    primaryContainer = DarkPrimaryContainer,
    onPrimaryContainer = DarkOnPrimaryContainer,
    secondary = Color(0xFFEAC17A),
    onSecondary = Color(0xFF452E00),
    secondaryContainer = Color(0xFF624300),
    onSecondaryContainer = Color(0xFFFFE5B8),
    tertiary = Color(0xFF8ED3E2),
    background = DarkBackground,
    onBackground = Color(0xFFECE0E4),
    surface = DarkSurface,
    onSurface = Color(0xFFECE0E4),
    surfaceVariant = DarkSurfaceVariant,
    onSurfaceVariant = Color(0xFFD5C2C8)
)

@Composable
fun BottomNavigationComposeTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit
) {
    val colorScheme = if (darkTheme) DarkColors else LightColors

    MaterialTheme(
        colorScheme = colorScheme,
        typography = AppTypography,
        content = content
    )
}
