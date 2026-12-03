package demo

/**
 * Nord Recharged theme preview.
 */
data class Theme(
    val name: String,
    val dark: Boolean,
    val features: List<String> = listOf("contrast", "languages", "UI"),
)

fun main() {
    val theme = Theme("Nord Recharged", dark = true)
    // Print the theme features
    println(theme)
    for ((index, feature) in theme.features.withIndex()) {
        println("${index + 1}: $feature")
    }
}
