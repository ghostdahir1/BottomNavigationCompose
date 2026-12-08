package com.upp.bottomnavigationcompose.ui.pages

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.DarkMode
import androidx.compose.material.icons.outlined.Info
import androidx.compose.material.icons.automirrored.outlined.Label
import androidx.compose.material.icons.outlined.Notifications
import androidx.compose.material3.ElevatedCard
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp

/**
 * Pantalla de Configuracion (indice 2 de la barra de navegacion inferior).
 * Permite modificar en vivo propiedades visuales de la barra inferior y del tema:
 * modo oscuro, visibilidad de insignias (Badge) y alwaysShowLabel en NavigationBarItem.
 */
@Composable
fun SettingsPage(
    darkModeEnabled: Boolean,
    showBadges: Boolean,
    alwaysShowLabels: Boolean,
    onToggleDarkMode: (Boolean) -> Unit,
    onToggleBadges: (Boolean) -> Unit,
    onToggleAlwaysShowLabels: (Boolean) -> Unit,
    modifier: Modifier = Modifier
) {
    Column(
        modifier = modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 16.dp, vertical = 14.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        Text(
            text = "Preferencias de Navegación y Tema",
            style = MaterialTheme.typography.titleMedium,
            color = MaterialTheme.colorScheme.primary
        )

        ElevatedCard(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(16.dp)
        ) {
            Column(modifier = Modifier.padding(horizontal = 16.dp, vertical = 8.dp)) {
                SettingToggleRow(
                    icon = Icons.Outlined.DarkMode,
                    title = "Modo oscuro",
                    subtitle = "Alterna entre esquema claro y oscuro en Material 3.",
                    checked = darkModeEnabled,
                    onCheckedChange = onToggleDarkMode
                )
                HorizontalDivider()
                SettingToggleRow(
                    icon = Icons.Outlined.Notifications,
                    title = "Mostrar contador de insignias (Badge)",
                    subtitle = "Controla la visibilidad del componente BadgedBox en Notificaciones.",
                    checked = showBadges,
                    onCheckedChange = onToggleBadges
                )
                HorizontalDivider()
                SettingToggleRow(
                    icon = Icons.AutoMirrored.Outlined.Label,
                    title = "Etiquetas siempre visibles",
                    subtitle = "Activa o desactiva alwaysShowLabel en cada NavigationBarItem.",
                    checked = alwaysShowLabels,
                    onCheckedChange = onToggleAlwaysShowLabels
                )
            }
        }

        ElevatedCard(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(16.dp)
        ) {
            Column(
                modifier = Modifier.padding(16.dp),
                verticalArrangement = Arrangement.spacedBy(6.dp)
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(
                        imageVector = Icons.Outlined.Info,
                        contentDescription = null,
                        tint = MaterialTheme.colorScheme.primary
                    )
                    Spacer(modifier = Modifier.width(8.dp))
                    Text(
                        text = "Ficha Académica de la Práctica",
                        style = MaterialTheme.typography.titleMedium
                    )
                }
                Spacer(modifier = Modifier.height(4.dp))
                MetadataRow("Institución:", "Universidad Politécnica de Pachuca (UPP)")
                MetadataRow("Programa:", "Ing. en TI e Innovación Digital")
                MetadataRow("Asignatura:", "Desarrollo de Aplicaciones Móviles")
                MetadataRow("Práctica:", "Práctica 8 · Barra de Navegación Inferior")
                MetadataRow("Alumno:", "Lorenzana Hernández Aarón Dahir")
                MetadataRow("Matrícula:", "2531126341 · Grupo TIID 4-02")
                MetadataRow("Docente:", "Miguel Ángel Montoya Cerro")
            }
        }
    }
}

@Composable
private fun SettingToggleRow(
    icon: ImageVector,
    title: String,
    subtitle: String,
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit
) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(
            imageVector = icon,
            contentDescription = null,
            tint = MaterialTheme.colorScheme.primary
        )
        Spacer(modifier = Modifier.width(12.dp))
        Column(modifier = Modifier.weight(1f)) {
            Text(
                text = title,
                style = MaterialTheme.typography.titleMedium
            )
            Text(
                text = subtitle,
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        Spacer(modifier = Modifier.width(8.dp))
        Switch(
            checked = checked,
            onCheckedChange = onCheckedChange
        )
    }
}

@Composable
private fun MetadataRow(label: String, value: String) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.spacedBy(6.dp)
    ) {
        Text(
            text = label,
            style = MaterialTheme.typography.bodyMedium,
            fontWeight = FontWeight.SemiBold,
            color = MaterialTheme.colorScheme.onSurface
        )
        Text(
            text = value,
            style = MaterialTheme.typography.bodyMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )
    }
}
