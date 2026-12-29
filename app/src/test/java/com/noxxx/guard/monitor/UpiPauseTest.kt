package com.noxxx.guard.monitor

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class UpiPauseTest {
    @Test fun recognizesMajorIndianUpiApps() {
        assertTrue(UpiPause.isUpiApp("com.google.android.apps.nbu.paisa.user"))
        assertTrue(UpiPause.isUpiApp("com.phonepe.app"))
        assertTrue(UpiPause.isUpiApp("net.one97.paytm"))
        assertTrue(UpiPause.isUpiApp("in.org.npci.upiapp"))
    }

    @Test fun ignoresNonUpiApps() {
        assertFalse(UpiPause.isUpiApp("com.android.chrome"))
        assertFalse(UpiPause.isUpiApp("com.reddit.frontpage"))
        assertFalse(UpiPause.isUpiApp("com.noxxx.guard"))
    }

    @Test fun pauseDurationIsTenMinutes() {
        assertEquals(10 * 60_000L, UpiPause.PAUSE_DURATION_MS)
    }
}
