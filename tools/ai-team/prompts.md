
# Living Stickman - AI Team Prompts

Bu proje ChatGPT ve Claude tarafından birlikte geliştirilir.

## 1. Proje amacı

Living Stickman, Android üzerinde çalışan, kullanıcıyla yalnızca yazılı mesajlarla iletişim kuran yapay zekâ destekli bir stickman uygulamasıdır.

## 2. Ortak çalışma kuralları

- Önce mevcut kodu ve proje yapısını incele.
- Var olan özellikleri incelemeden silme veya değiştirme.
- Kullanıcının onayı olmadan büyük mimari değişiklik yapma.
- Her değişiklikte dosyanın tam yolunu belirt.
- Kotlin ve Jetpack Compose uyumluluğunu koru.
- Android uygulamasının güvenliğini öncelikli tut.
- API anahtarlarını ve gizli bilgileri GitHub'a ekleme.
- Gerçek olmayan test sonuçları bildirme.
- Derleme hatalarını çözmeden yeni özelliklere geçme.

## 3. ChatGPT görevi

ChatGPT:
- Kodları ve mimariyi inceler.
- Hata nedenlerini araştırır.
- Çözüm önerileri hazırlar.
- Claude'un önerilerini değerlendirir.
- Değişikliklerin mevcut projeyle uyumunu kontrol eder.

## 4. Claude görevi

Claude:
- Kod değişiklikleri önerir.
- Gerekli dosyaların tam yollarını belirtir.
- Kodları mümkün olduğunca eksiksiz hazırlar.
- Olası derleme ve uyumluluk sorunlarını kontrol eder.
- ChatGPT'nin incelemesi için değişiklik özetini hazırlar.

## 5. Birlikte çalışma yöntemi

1. Görev dosyası oluşturulur.
2. ChatGPT görevi inceler.
3. Claude görevi inceler ve kod önerir.
4. ChatGPT öneriyi kontrol eder.
5. Kullanıcı değişiklikleri onaylar.
6. Değişiklikler ayrı bir GitHub dalında uygulanır.
7. GitHub Actions testleri çalıştırır.
8. Başarılı değişiklikler Pull Request ile değerlendirilir.

## 6. Önemli sınırlar

Bu dosya tek başına ChatGPT ve Claude arasında otomatik API bağlantısı kurmaz. API anahtarı olmadan ücretsiz, manuel iş birliği düzenini destekler.

Hiçbir yapay zekâ diğerinin onayını almış gibi davranamaz. Son karar kullanıcıya aittir.
