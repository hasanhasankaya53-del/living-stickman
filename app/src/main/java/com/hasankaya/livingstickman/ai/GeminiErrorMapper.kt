
package com.hasankaya.livingstickman.ai

import com.google.firebase.ai.type.ContentBlockedException
import com.google.firebase.ai.type.PromptBlockedException
import com.google.firebase.ai.type.QuotaExceededException
import com.google.firebase.ai.type.RequestTimeoutException
import com.google.firebase.ai.type.ServerException
import com.google.firebase.ai.type.ServiceDisabledException
import com.google.firebase.ai.type.SerializationException as FirebaseSerializationException
import kotlinx.coroutines.CancellationException
import java.io.IOException

internal object GeminiErrorMapper {

    private const val MAX_CAUSE_DEPTH = 8

    fun codeFor(throwable: Throwable): String {
        var current: Throwable? = throwable

        for (depth in 0 until MAX_CAUSE_DEPTH) {
            val node = current ?: break

            if (node is CancellationException) {
                throw node
            }

            classify(node)?.let { return it }

            val next = node.cause
            current = if (next === node) null else next
        }

        return RejectCodes.UNKNOWN
    }

    private fun classify(throwable: Throwable): String? =
        when (throwable) {
            is PromptBlockedException,
            is ContentBlockedException ->
                RejectCodes.BLOCKED

            is QuotaExceededException ->
                RejectCodes.QUOTA

            is ServiceDisabledException,
            is ServerException,
            is RequestTimeoutException ->
                RejectCodes.SERVICE_UNAVAILABLE

            is FirebaseSerializationException ->
                RejectCodes.INVALID_SERVER_RESPONSE

            is IOException ->
                RejectCodes.OFFLINE

            else -> null
        }
}
