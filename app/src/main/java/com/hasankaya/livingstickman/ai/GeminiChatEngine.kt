package com.hasankaya.livingstickman.ai

import kotlinx.coroutines.CancellationException

internal class GeminiChatEngine(
    private val gateway: GeminiGateway,
) : ChatEngine {

    override val state: ChatEngineState = ChatEngineState.Ready

    override suspend fun send(request: ChatRequest): ChatResult {
        if (request.message.isBlank()) {
            return ChatResult.Failure(
                ChatFailure.Rejected(
                    RejectCodes.EMPTY_MESSAGE,
                    "Mesaj boş olamaz.",
                ),
            )
        }

        return try {
            val conversation = ConversationPreparer.prepare(
                history = request.history,
                message = request.message,
            )

            val reply = gateway.generate(
                systemInstruction = PersonaPrompt.build(
                    personality = request.personality,
                    memories = request.memories,
                ),
                history = conversation.history,
                message = conversation.message,
            )

            if (reply.isBlank()) {
                ChatResult.Failure(ChatFailure.InvalidResponse)
            } else {
                ChatResult.Success(ChatReply(text = reply.trim()))
            }
        } catch (exception: CancellationException) {
            throw exception
        } catch (exception: GeminiFailureException) {
            ChatResult.Failure(failureFor(exception.code))
        } catch (exception: Exception) {
            ChatResult.Failure(failureFor(GeminiErrorMapper.codeFor(exception)))
        }
    }

    /**
     * Hata koduna göre arayüze giden hatayı üretir. Kullanıcıya giden metinler
     * sabittir; istisna sınıfı veya mesajı hiçbir zaman buraya taşınmaz.
     */
    private fun failureFor(code: String): ChatFailure = when (code) {
        RejectCodes.OFFLINE -> ChatFailure.Offline

        RejectCodes.EMPTY_RESPONSE,
        RejectCodes.INVALID_SERVER_RESPONSE -> ChatFailure.InvalidResponse

        RejectCodes.BLOCKED -> ChatFailure.Rejected(code, "Mesaj engellendi.")
        RejectCodes.QUOTA -> ChatFailure.Rejected(code, "Kullanım sınırına ulaşıldı.")
        RejectCodes.SERVICE_UNAVAILABLE ->
            ChatFailure.Rejected(code, "Hizmet şu anda kullanılamıyor.")

        else -> ChatFailure.Rejected(RejectCodes.UNKNOWN, "Beklenmeyen bir hata oluştu.")
    }
}
