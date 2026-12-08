package com.upp.bottomnavigationcompose

import com.upp.bottomnavigationcompose.model.BottomNavState
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Pruebas unitarias locales para validar la logica de navegacion inferior
 * y la reactividad del contador de insignias (Badge) en BottomNavState.
 */
class NavigationStateTest {

    @Test
    fun estadoInicial_tieneInicioSeleccionadoYCincoSinLeer() {
        val state = BottomNavState()
        assertEquals(0, state.selectedIndex)
        assertEquals(5, state.unreadCount)
        assertEquals(5, state.effectiveBadgeCount)
        assertTrue(state.showBadges)
        assertTrue(state.alwaysShowLabels)
    }

    @Test
    fun seleccionarPestana_validaLimitesDelIndice() {
        val initial = BottomNavState()
        assertEquals(1, initial.selectTab(1).selectedIndex)
        assertEquals(2, initial.selectTab(2).selectedIndex)
        assertEquals(0, initial.selectTab(-3).selectedIndex)
        assertEquals(2, initial.selectTab(99).selectedIndex)
    }

    @Test
    fun marcarComoLeida_decrementaBadgeEnUnoYEsIdempotente() {
        val initial = BottomNavState()
        val afterFirst = initial.markAsRead(1)
        assertEquals(4, afterFirst.unreadCount)
        assertEquals(4, afterFirst.effectiveBadgeCount)

        val afterRepeat = afterFirst.markAsRead(1)
        assertEquals(4, afterRepeat.unreadCount)
    }

    @Test
    fun marcarTodasComoLeidas_llevaContadorACero() {
        val state = BottomNavState().markAllAsRead()
        assertEquals(0, state.unreadCount)
        assertEquals(0, state.effectiveBadgeCount)
        assertTrue(state.notifications.all { it.isRead })
    }

    @Test
    fun desactivarInsignias_ocultaBadgeSinPerderSinLeer() {
        val state = BottomNavState(showBadges = false)
        assertEquals(5, state.unreadCount)
        assertEquals(0, state.effectiveBadgeCount)
    }

    @Test
    fun agregarNotificacion_incrementaContadorYAgregaAlInicio() {
        val initial = BottomNavState()
        val updated = initial.addSampleNotification()
        assertEquals(6, updated.unreadCount)
        assertEquals(6, updated.notifications.size)
        assertFalse(updated.notifications.first().isRead)
    }

    @Test
    fun restaurarNotificaciones_reestableceLasCincoIniciales() {
        val cleared = BottomNavState().markAllAsRead()
        assertEquals(0, cleared.unreadCount)

        val restored = cleared.resetNotifications()
        assertEquals(5, restored.unreadCount)
        assertEquals(5, restored.notifications.size)
    }
}
