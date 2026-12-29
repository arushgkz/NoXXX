package com.noxxx.guard.monitor

import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.provider.Settings
import androidx.core.app.NotificationCompat
import com.noxxx.guard.R

/**
 * Automatically pauses the Accessibility service when a UPI payment app opens (so GPay/UPI apps
 * don't block payments over unverified Accessibility access) and reminds the user after 10 minutes
 * to turn it back on.
 *
 * Note: Android allows an AccessibilityService to disable itself via disableSelf(), but forbids
 * re-enabling itself without user interaction.
 */
object UpiPause {
    const val PAUSE_DURATION_MS = 10 * 60_000L

    private const val PREFS = "upi_pause"
    private const val KEY_PAUSED_UNTIL = "paused_until_ms"
    private const val CHANNEL_ID = "upi_reminder"
    private const val NOTIFICATION_ID = 9002
    private const val ALARM_REQUEST_CODE = 9002

    val PACKAGES = setOf(
        "com.google.android.apps.nbu.paisa.user", // Google Pay (GPay)
        "com.phonepe.app",                        // PhonePe
        "net.one97.paytm",                        // Paytm
        "in.org.npci.upiapp",                     // BHIM
        "com.dreamplug.androidapp",               // CRED
        "com.mobikwik_new",                       // MobiKwik
        "com.freecharge.android",                 // Freecharge
        "com.naviapp",                            // Navi
        "money.super.payments",                   // super.money
        "com.sbi.upi",                            // BHIM SBI Pay
        "com.sbi.lotusintouch",                   // YONO SBI
        "com.csam.icici.bank.imobile",            // iMobile Pay
        "com.snapwork.hdfc",                      // HDFC Bank
        "com.axis.mobile",                        // Axis Mobile
    )

    fun isUpiApp(pkg: String): Boolean = pkg in PACKAGES

    fun isPaused(context: Context): Boolean {
        val until = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getLong(KEY_PAUSED_UNTIL, 0L)
        return System.currentTimeMillis() < until
    }

    /** Marks the service as intentionally paused for UPI and schedules a 10-minute reminder. */
    fun markPausedAndScheduleReminder(context: Context) {
        val until = System.currentTimeMillis() + PAUSE_DURATION_MS
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            .edit()
            .putLong(KEY_PAUSED_UNTIL, until)
            .apply()

        val alarm = context.getSystemService(AlarmManager::class.java) ?: return
        val pi = reminderPendingIntent(context)
        alarm.cancel(pi)
        alarm.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, until, pi)
    }

    /** Clears the pause state, cancels any pending alarm, and dismisses the reminder notification. */
    fun clearPause(context: Context) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            .edit()
            .remove(KEY_PAUSED_UNTIL)
            .apply()
        context.getSystemService(AlarmManager::class.java)?.cancel(reminderPendingIntent(context))
        context.getSystemService(NotificationManager::class.java)?.cancel(NOTIFICATION_ID)
    }

    internal fun showReminderNotification(context: Context) {
        val nm = context.getSystemService(NotificationManager::class.java) ?: return
        if (nm.getNotificationChannel(CHANNEL_ID) == null) {
            val channel = NotificationChannel(CHANNEL_ID, "UPI pause reminders", NotificationManager.IMPORTANCE_HIGH).apply {
                description = "Reminds you to turn Accessibility back on after a UPI payment pause"
            }
            nm.createNotificationChannel(channel)
        }
        val settingsIntent = Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
        }
        val pi = PendingIntent.getActivity(
            context,
            ALARM_REQUEST_CODE,
            settingsIntent,
            PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        )
        val notification = NotificationCompat.Builder(context, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_launcher_monochrome)
            .setContentTitle("Turn NoXXX back on")
            .setContentText("Your 10-minute UPI pause ended. Tap to re-enable Accessibility.")
            .setStyle(
                NotificationCompat.BigTextStyle()
                    .bigText("Your 10-minute UPI payment pause has ended. Tap to open Accessibility settings and turn NoXXX back on."),
            )
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setAutoCancel(true)
            .setContentIntent(pi)
            .build()
        nm.notify(NOTIFICATION_ID, notification)
    }

    private fun reminderPendingIntent(context: Context): PendingIntent {
        val intent = Intent(context, UpiReminderReceiver::class.java)
        return PendingIntent.getBroadcast(
            context,
            ALARM_REQUEST_CODE,
            intent,
            PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        )
    }
}

/** Fires 10 minutes after a UPI payment auto-pause to remind the user to re-enable Accessibility. */
class UpiReminderReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (GuardAccessibilityService.isRunning) {
            UpiPause.clearPause(context)
            return
        }
        UpiPause.showReminderNotification(context)
    }
}
