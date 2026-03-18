package mikhail.shell.dummy.commons.text

import org.apache.commons.text.StringSubstitutor
import org.apache.commons.text.lookup.StringLookupFactory
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RestController

@RestController
@RequestMapping("/api/text")
class TextGeneratingController {
    @PostMapping("/substitute")
    fun substitute(@RequestBody request: TextSubstitutionRequest): String {
        val lookUp = StringLookupFactory.INSTANCE.interpolatorStringLookup(request.substitutions)
        val substitutor = StringSubstitutor(lookUp)
        return substitutor.replace(request.template)
    }
}

data class TextSubstitutionRequest(
    val template: String,
    val substitutions: Map<String, String>
)